from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from .models import Task
import json


class AuthenticationTestCase(TestCase):
    """Test cases for authentication endpoints"""
    
    def setUp(self):
        self.client = APIClient()
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'password2': 'testpass123',
        }
    
    def test_user_registration(self):
        """Test user registration"""
        response = self.client.post('/api/auth/register/', self.user_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('token', response.data)
        self.assertIn('user', response.data)
        self.assertEqual(response.data['user']['username'], 'testuser')
    
    def test_user_registration_password_mismatch(self):
        """Test registration with password mismatch"""
        self.user_data['password2'] = 'differentpass'
        response = self.client.post('/api/auth/register/', self.user_data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_user_login(self):
        """Test user login"""
        # First register a user
        User.objects.create_user(
            username='loginuser',
            email='login@example.com',
            password='loginpass123'
        )
        
        response = self.client.post('/api/auth/login/', {
            'username': 'loginuser',
            'password': 'loginpass123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)
    
    def test_user_login_invalid_credentials(self):
        """Test login with invalid credentials"""
        response = self.client.post('/api/auth/login/', {
            'username': 'nonexistent',
            'password': 'wrongpass'
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_get_current_user(self):
        """Test getting current user info"""
        # Create and authenticate user
        user = User.objects.create_user(
            username='currentuser',
            email='current@example.com',
            password='pass123'
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        
        response = self.client.get('/api/auth/me/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'currentuser')


class TaskTestCase(TestCase):
    """Test cases for task endpoints"""
    
    def setUp(self):
        self.client = APIClient()
        # Create a test user
        self.user = User.objects.create_user(
            username='taskuser',
            email='task@example.com',
            password='taskpass123'
        )
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
    
    def test_create_task(self):
        """Test creating a new task"""
        task_data = {
            'title': 'Test Task',
            'description': 'This is a test task',
            'completed': False
        }
        response = self.client.post('/api/tasks/', task_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], 'Test Task')
        self.assertEqual(response.data['completed'], False)
    
    def test_get_task_list(self):
        """Test getting list of tasks"""
        # Create some tasks
        Task.objects.create(title='Task 1', user=self.user)
        Task.objects.create(title='Task 2', user=self.user)
        
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
    
    def test_get_task_detail(self):
        """Test getting a specific task"""
        task = Task.objects.create(title='Detail Task', user=self.user)
        response = self.client.get(f'/api/tasks/{task.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Detail Task')
    
    def test_update_task(self):
        """Test updating a task"""
        task = Task.objects.create(title='Original Task', user=self.user)
        update_data = {
            'title': 'Updated Task',
            'completed': True
        }
        response = self.client.put(f'/api/tasks/{task.id}/', update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated Task')
        self.assertEqual(response.data['completed'], True)
    
    def test_delete_task(self):
        """Test deleting a task"""
        task = Task.objects.create(title='Task to Delete', user=self.user)
        response = self.client.delete(f'/api/tasks/{task.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Task.objects.filter(id=task.id).exists())
    
    def test_user_cannot_access_other_users_tasks(self):
        """Test that users can only see their own tasks"""
        other_user = User.objects.create_user(
            username='otheruser',
            email='other@example.com',
            password='otherpass123'
        )
        Task.objects.create(title='Other User Task', user=other_user)
        
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)
    
    def test_unauthorized_access(self):
        """Test that unauthenticated users cannot access tasks"""
        self.client.credentials()  # Remove authentication
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


