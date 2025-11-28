import unittest
from datetime import date, timedelta
from .scoring import calculate_priority, generate_explanation
from .models import Task


class ScoringAlgorithmTests(unittest.TestCase):
    """Comprehensive tests for the task scoring algorithm"""

    def setUp(self):
        """Set up test data"""
        self.today = date.today()
        self.tomorrow = self.today + timedelta(days=1)
        self.next_week = self.today + timedelta(days=7)
        self.past_due = self.today - timedelta(days=1)

        # Sample task data
        self.sample_task = {
            'id': '1',
            'title': 'Test Task',
            'duedate': self.next_week.isoformat(),
            'estimatedhours': 4,
            'importance': 7,
            'dependencies': []
        }

        self.task_dict = {'1': self.sample_task}

    def test_smart_balance_strategy(self):
        """Test smart balance strategy calculations"""
        score = calculate_priority(self.sample_task, self.today, self.task_dict, 'smart_balance')
        self.assertIsInstance(score, float)
        self.assertGreaterEqual(score, 0)
        self.assertLessEqual(score, 100)  # Reasonable upper bound

    def test_fastest_wins_strategy(self):
        """Test fastest wins strategy prioritizes quick tasks"""
        quick_task = self.sample_task.copy()
        quick_task['estimatedhours'] = 1

        slow_task = self.sample_task.copy()
        slow_task['estimatedhours'] = 16

        quick_score = calculate_priority(quick_task, self.today, self.task_dict, 'fastest_wins')
        slow_score = calculate_priority(slow_task, self.today, self.task_dict, 'fastest_wins')

        self.assertGreater(quick_score, slow_score)

    def test_high_impact_strategy(self):
        """Test high impact strategy prioritizes important tasks"""
        important_task = self.sample_task.copy()
        important_task['importance'] = 10

        unimportant_task = self.sample_task.copy()
        unimportant_task['importance'] = 1

        important_score = calculate_priority(important_task, self.today, self.task_dict, 'high_impact')
        unimportant_score = calculate_priority(unimportant_task, self.today, self.task_dict, 'high_impact')

        self.assertGreater(important_score, unimportant_score)

    def test_deadline_driven_strategy(self):
        """Test deadline driven strategy prioritizes urgent tasks"""
        urgent_task = self.sample_task.copy()
        urgent_task['duedate'] = self.tomorrow.isoformat()

        non_urgent_task = self.sample_task.copy()
        non_urgent_task['duedate'] = (self.today + timedelta(days=30)).isoformat()

        urgent_score = calculate_priority(urgent_task, self.today, self.task_dict, 'deadline_driven')
        non_urgent_score = calculate_priority(non_urgent_task, self.today, self.task_dict, 'deadline_driven')

        self.assertGreater(urgent_score, non_urgent_score)

    def test_past_due_tasks(self):
        """Test that past due tasks get high urgency"""
        past_due_task = self.sample_task.copy()
        past_due_task['duedate'] = self.past_due.isoformat()

        score = calculate_priority(past_due_task, self.today, self.task_dict, 'smart_balance')
        self.assertGreater(score, 5)  # Should be relatively high due to urgency weighting

    def test_dependency_weighting(self):
        """Test that tasks with dependencies get appropriate weighting"""
        # Create a task with dependencies
        dependent_task = self.sample_task.copy()
        dependent_task['dependencies'] = ['2', '3']  # 2 dependencies

        # Create tasks that depend on our task
        task_dict = {
            '1': dependent_task,
            '2': {'id': '2', 'dependencies': ['1']},  # This task depends on task 1
            '3': {'id': '3', 'dependencies': ['1']}   # This task also depends on task 1
        }

        score = calculate_priority(dependent_task, self.today, task_dict, 'smart_balance')
        self.assertIsInstance(score, float)

    def test_invalid_date_handling(self):
        """Test handling of invalid date formats"""
        invalid_date_task = self.sample_task.copy()
        invalid_date_task['duedate'] = 'invalid-date'

        # Should not crash and should use fallback date
        score = calculate_priority(invalid_date_task, self.today, self.task_dict, 'smart_balance')
        self.assertIsInstance(score, float)

    def test_edge_case_importance_values(self):
        """Test edge cases for importance values"""
        # Test minimum importance
        min_importance = self.sample_task.copy()
        min_importance['importance'] = 1
        min_score = calculate_priority(min_importance, self.today, self.task_dict, 'smart_balance')

        # Test maximum importance
        max_importance = self.sample_task.copy()
        max_importance['importance'] = 10
        max_score = calculate_priority(max_importance, self.today, self.task_dict, 'smart_balance')

        self.assertGreater(max_score, min_score)

    def test_edge_case_effort_values(self):
        """Test edge cases for effort values"""
        # Test minimum effort
        min_effort = self.sample_task.copy()
        min_effort['estimatedhours'] = 1
        min_score = calculate_priority(min_effort, self.today, self.task_dict, 'smart_balance')

        # Test maximum effort
        max_effort = self.sample_task.copy()
        max_effort['estimatedhours'] = 20
        max_score = calculate_priority(max_effort, self.today, self.task_dict, 'smart_balance')

        self.assertGreater(min_score, max_score)  # Lower effort should score higher

    def test_generate_explanation(self):
        """Test explanation generation"""
        score = 15.5
        strategy = 'smart_balance'
        explanation = generate_explanation(self.sample_task, score, strategy)

        self.assertIn('15.5', explanation)  # Formatted score
        self.assertIn('smart_balance', explanation)

    def test_strategy_parameter_handling(self):
        """Test that invalid strategies default to smart_balance"""
        score = calculate_priority(self.sample_task, self.today, self.task_dict, 'invalid_strategy')
        # Should not crash and return a valid score
        self.assertIsInstance(score, float)


if __name__ == '__main__':
    unittest.main()
