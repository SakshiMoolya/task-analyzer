import unittest
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from datetime import date, timedelta


class APIEndpointsTests(APITestCase):
    """Tests for all API endpoints"""

    def setUp(self):
        """Set up test data"""
        self.sample_tasks = [
            {
                'id': '1',
                'title': 'Fix login bug',
                'duedate': (date.today() + timedelta(days=7)).isoformat(),
                'estimatedhours': 3,
                'importance': 8,
                'dependencies': []
            },
            {
                'id': '2',
                'title': 'Update UI',
                'duedate': (date.today() + timedelta(days=5)).isoformat(),
                'estimatedhours': 8,
                'importance': 6,
                'dependencies': ['1']
            }
        ]

    def test_task_analyze_endpoint(self):
        """Test the task analyze endpoint"""
        url = reverse('task_analyze')
        data = {
            'tasks': self.sample_tasks,
            'strategy': 'smart_balance'
        }

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('tasks', response.data)

        # Check that tasks have priority scores
        tasks = response.data['tasks']
        self.assertEqual(len(tasks), 2)
        for task in tasks:
            self.assertIn('priority_score', task)
            self.assertIn('explanation', task)

    def test_task_analyze_invalid_data(self):
        """Test task analyze with invalid data"""
        url = reverse('task_analyze')
        data = {'invalid': 'data'}

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_suggest_top_3_endpoint(self):
        """Test the suggest top 3 endpoint"""
        url = reverse('suggest_top_3')

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('top_tasks', response.data)
        self.assertIn('message', response.data)

        # Should return exactly 3 tasks
        self.assertEqual(len(response.data['top_tasks']), 3)

    def test_eisenhower_matrix_endpoint(self):
        """Test the Eisenhower matrix endpoint"""
        url = reverse('eisenhower_matrix')
        data = {'tasks': self.sample_tasks}

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Check matrix structure
        matrix = response.data
        self.assertIn('do_first', matrix)
        self.assertIn('schedule', matrix)
        self.assertIn('delegate', matrix)
        self.assertIn('eliminate', matrix)

    def test_dependencies_graph_endpoint(self):
        """Test the dependencies graph endpoint"""
        url = reverse('dependencies_graph')
        data = {'tasks': self.sample_tasks}

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Check graph structure
        graph = response.data
        self.assertIn('nodes', graph)
        self.assertIn('edges', graph)
        self.assertIn('cycles', graph)
        self.assertIn('warnings', graph)

    def test_dependencies_graph_with_cycles(self):
        """Test dependencies graph with circular dependencies"""
        cyclic_tasks = [
            {
                'id': '1',
                'title': 'Task 1',
                'duedate': (date.today() + timedelta(days=7)).isoformat(),
                'estimatedhours': 3,
                'importance': 8,
                'dependencies': ['2']
            },
            {
                'id': '2',
                'title': 'Task 2',
                'duedate': (date.today() + timedelta(days=5)).isoformat(),
                'estimatedhours': 8,
                'importance': 6,
                'dependencies': ['1']
            }
        ]

        url = reverse('dependencies_graph')
        data = {'tasks': cyclic_tasks}

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Should detect cycles
        self.assertGreater(len(response.data['cycles']), 0)
        self.assertGreater(len(response.data['warnings']), 0)

    def test_different_strategies(self):
        """Test different prioritization strategies"""
        strategies = ['smart_balance', 'fastest_wins', 'high_impact', 'deadline_driven']

        for strategy in strategies:
            with self.subTest(strategy=strategy):
                url = reverse('task_analyze')
                data = {
                    'tasks': self.sample_tasks,
                    'strategy': strategy
                }

                response = self.client.post(url, data, format='json')
                self.assertEqual(response.status_code, status.HTTP_200_OK)

                # Verify tasks are sorted by priority score
                tasks = response.data['tasks']
                scores = [task['priority_score'] for task in tasks]
                self.assertEqual(scores, sorted(scores, reverse=True))

    def test_empty_task_list(self):
        """Test endpoints with empty task list"""
        url = reverse('task_analyze')
        data = {'tasks': []}

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['tasks']), 0)

    def test_invalid_strategy(self):
        """Test with invalid strategy (should default to smart_balance)"""
        url = reverse('task_analyze')
        data = {
            'tasks': self.sample_tasks,
            'strategy': 'invalid_strategy'
        }

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Should still work and return valid scores

    def test_malformed_task_data(self):
        """Test with malformed task data"""
        malformed_tasks = [
            {
                'id': '1',
                'title': 'Incomplete Task',
                # Missing required fields
            }
        ]

        url = reverse('task_analyze')
        data = {'tasks': malformed_tasks}

        response = self.client.post(url, data, format='json')
        # Should handle gracefully or return validation errors
        self.assertIn(response.status_code, [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST])


if __name__ == '__main__':
    unittest.main()
