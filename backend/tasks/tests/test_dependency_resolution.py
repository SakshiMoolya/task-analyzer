import unittest
from tasks.scoring import detect_circular_dependencies, generate_dependency_graph


class DependencyResolutionTests(unittest.TestCase):
    """Tests for dependency resolution and cycle detection"""

    def test_no_circular_dependencies(self):
        """Test tasks with no circular dependencies"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': []},
            '2': {'id': '2', 'title': 'Task 2', 'dependencies': ['1']},
            '3': {'id': '3', 'title': 'Task 3', 'dependencies': ['2']},
        }

        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 0)

    def test_simple_circular_dependency(self):
        """Test simple circular dependency (A -> B -> A)"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': ['2']},
            '2': {'id': '2', 'title': 'Task 2', 'dependencies': ['1']},
        }

        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 1)
        self.assertIn(['1', '2', '1'], cycles)

    def test_complex_circular_dependency(self):
        """Test complex circular dependency (A -> B -> C -> A)"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': ['3']},
            '2': {'id': '2', 'title': 'Task 2', 'dependencies': ['1']},
            '3': {'id': '3', 'title': 'Task 3', 'dependencies': ['2']},
        }

        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 1)
        # Should detect the cycle in some order
        cycle = cycles[0]
        self.assertEqual(len(cycle), 4)  # A -> B -> C -> A
        self.assertEqual(cycle[0], cycle[-2])  # First and second-to-last should be same

    def test_multiple_circular_dependencies(self):
        """Test multiple separate circular dependencies"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': ['2']},
            '2': {'id': '2', 'title': 'Task 2', 'dependencies': ['1']},
            '3': {'id': '3', 'title': 'Task 3', 'dependencies': ['4']},
            '4': {'id': '4', 'title': 'Task 4', 'dependencies': ['3']},
            '5': {'id': '5', 'title': 'Task 5', 'dependencies': []},
        }

        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 2)

    def test_self_dependency(self):
        """Test task that depends on itself"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': ['1']},
        }

        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 1)
        self.assertEqual(cycles[0], ['1', '1'])

    def test_dependency_graph_generation(self):
        """Test dependency graph generation for visualization"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': []},
            '2': {'id': '2', 'title': 'Task 2', 'dependencies': ['1']},
            '3': {'id': '3', 'title': 'Task 3', 'dependencies': ['1', '2']},
        }

        graph = generate_dependency_graph(task_dict)

        # Check nodes
        self.assertEqual(len(graph['nodes']), 3)
        node_ids = [node['id'] for node in graph['nodes']]
        self.assertIn('1', node_ids)
        self.assertIn('2', node_ids)
        self.assertIn('3', node_ids)

        # Check edges
        self.assertEqual(len(graph['edges']), 3)  # 1->2, 1->3, 2->3

        # Check no cycles detected
        self.assertEqual(len(graph['cycles']), 0)
        self.assertEqual(len(graph['warnings']), 0)

    def test_dependency_graph_with_cycles(self):
        """Test dependency graph generation with cycles"""
        task_dict = {
            '1': {'id': '1', 'title': 'Task 1', 'dependencies': ['2']},
            '2': {'id': '2', 'title': 'Task 2', 'dependencies': ['1']},
        }

        graph = generate_dependency_graph(task_dict)

        # Check nodes marked as cycle
        cycle_nodes = [node for node in graph['nodes'] if node['group'] == 'cycle']
        self.assertEqual(len(cycle_nodes), 2)

        # Check warnings
        self.assertEqual(len(graph['warnings']), 1)
        self.assertIn('Circular dependency detected', graph['warnings'][0])

    def test_empty_task_dict(self):
        """Test with empty task dictionary"""
        task_dict = {}
        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 0)

        graph = generate_dependency_graph(task_dict)
        self.assertEqual(len(graph['nodes']), 0)
        self.assertEqual(len(graph['edges']), 0)

    def test_dependency_resolution_order(self):
        """Test that dependency resolution works in correct order"""
        task_dict = {
            '1': {'id': '1', 'title': 'Foundation', 'dependencies': []},
            '2': {'id': '2', 'title': 'Middle', 'dependencies': ['1']},
            '3': {'id': '3', 'title': 'Top', 'dependencies': ['2']},
        }

        # This should not detect any cycles
        cycles = detect_circular_dependencies(task_dict)
        self.assertEqual(len(cycles), 0)

        # Graph should show proper dependency chain
        graph = generate_dependency_graph(task_dict)
        self.assertEqual(len(graph['edges']), 2)  # 1->2, 2->3


if __name__ == '__main__':
    unittest.main()
