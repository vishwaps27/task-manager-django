from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Task

class AuthAndTaskTests(APITestCase):
    def setUp(self):
        self.register_url = reverse('register')
        self.login_url = reverse('token_obtain_pair')
        self.tasks_url = '/api/tasks/'
        self.user = User.objects.create_user(username='alice', password='password')
        self.admin = User.objects.create_user(username='admin', password='adminpw', is_staff=True)

    def get_token(self, username='alice', password='password'):
        r = self.client.post(self.login_url, {'username': username, 'password': password}, format='json')
        return r.data.get('access')

    def test_register(self):
        r = self.client.post(self.register_url, {'username': 'bob', 'password': 'pw1234'}, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='bob').exists())

    def test_crud_task_owner(self):
        token = self.get_token()
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        # create
        r = self.client.post(self.tasks_url, {'title': 'Task1', 'description': 'Desc'}, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        task_id = r.data['id']

        # retrieve
        r = self.client.get(f'{self.tasks_url}{task_id}/')
        self.assertEqual(r.status_code, status.HTTP_200_OK)

        # update
        r = self.client.put(f'{self.tasks_url}{task_id}/', {'title': 'Task1 updated', 'description': 'Desc', 'completed': True}, format='json')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertTrue(r.data['completed'])

        # delete
        r = self.client.delete(f'{self.tasks_url}{task_id}/')
        self.assertEqual(r.status_code, status.HTTP_204_NO_CONTENT)

    def test_restrictions_non_owner(self):
        # alice creates a task
        token = self.get_token()
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        r = self.client.post(self.tasks_url, {'title': 'Alice task'}, format='json')
        task_id = r.data['id']

        # admin can access it
        admin_token = self.get_token(username='admin', password='adminpw')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {admin_token}')
        r = self.client.delete(f'{self.tasks_url}{task_id}/')
        self.assertEqual(r.status_code, status.HTTP_204_NO_CONTENT)

    def test_pagination_and_filtering(self):
        token = self.get_token()
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        # create several tasks
        for i in range(15):
            self.client.post(self.tasks_url, {'title': f'T{i}', 'completed': i%2==0}, format='json')

        r = self.client.get(self.tasks_url)  # default page_size=10
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(len(r.data['results']), 10)

        r = self.client.get(self.tasks_url + '?completed=true')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        for item in r.data['results']:
            self.assertTrue(item['completed'])
