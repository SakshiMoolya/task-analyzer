from datetime import date, timedelta
from typing import Dict, Any, List

def calculate_priority(task_data: Dict[str, Any], today: date, task_dict: Dict[str, Any], 
                      strategy: str = 'smart_balance') -> float:
    weights = {'urgency': 0.4, 'importance': 0.3, 'effort': 0.2, 'deps': 0.1}
    
    # Parse dates
    try:
        due_date = date.fromisoformat(task_data.get('duedate', ''))
    except:
        due_date = today + timedelta(days=7)
    
    importance = min(10, max(1, task_data.get('importance', 5)))
    effort = min(20, max(1, task_data.get('estimatedhours', 1)))
    
    # Strategy-specific logic
    if strategy == 'fastest_wins':
        return round(10 - effort / 2, 2)
    elif strategy == 'high_impact':
        return round(importance * 2, 2)
    elif strategy == 'deadline_driven':
        days_until_due = max(0, (due_date - today).days)
        return round(max(0, 10 - min(10, days_until_due)), 2)
    
    # Smart Balance
    days_until_due = max(0, (due_date - today).days)
    urgency = 15 if days_until_due < 0 else max(0, 10 - days_until_due)
    
    # Dependencies count
    dep_count = 0
    task_id = task_data.get('id', '')
    for t_id, t_data in task_dict.items():
        if t_id != task_id and any(d == task_id for d in t_data.get('dependencies', [])):
            dep_count += 1
    
    score = (urgency * weights['urgency'] +
             importance * weights['importance'] +
             (10 - effort/2) * weights['effort'] +
             dep_count * 3 * weights['deps'])
    
    return round(score, 2)

def generate_explanation(task_data: Dict[str, Any], score: float, strategy: str) -> str:
    return f"Priority score: {score:.1f} | Strategy: {strategy}"

def detect_circular_dependencies(task_dict: Dict[str, Any]) -> List[List[str]]:
    """Detect circular dependencies in task graph using DFS"""
    def dfs(task_id: str, visited: set, path: List[str]) -> List[str]:
        if task_id in path:
            # Found cycle - return the cycle
            cycle_start = path.index(task_id)
            return path[cycle_start:] + [task_id]

        if task_id in visited:
            return []

        visited.add(task_id)
        path.append(task_id)

        task = task_dict.get(task_id, {})
        dependencies = task.get('dependencies', [])

        for dep_id in dependencies:
            cycle = dfs(dep_id, visited, path)
            if cycle:
                return cycle

        path.pop()
        return []

    visited = set()
    cycles = []

    for task_id in task_dict:
        if task_id not in visited:
            cycle = dfs(task_id, visited, [])
            if cycle:
                cycles.append(cycle)

    return cycles

def generate_dependency_graph(task_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Generate dependency graph data for visualization"""
    cycles = detect_circular_dependencies(task_dict)

    # Build nodes and edges for visualization
    nodes = []
    edges = []

    for task_id, task in task_dict.items():
        # Check if this task is part of a cycle
        in_cycle = any(task_id in cycle for cycle in cycles)

        nodes.append({
            'id': task_id,
            'label': task.get('title', f'Task {task_id}'),
            'group': 'cycle' if in_cycle else 'normal'
        })

        # Add edges for dependencies
        for dep_id in task.get('dependencies', []):
            edges.append({
                'from': task_id,
                'to': dep_id,
                'label': 'depends on'
            })

    return {
        'nodes': nodes,
        'edges': edges,
        'cycles': cycles,
        'warnings': [
            f"Circular dependency detected: {' -> '.join(cycle)}"
            for cycle in cycles
        ] if cycles else []
    }

def generate_eisenhower_matrix(task_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Generate Eisenhower Matrix data categorizing tasks by urgency and importance"""
    today = date.today()
    matrix = {
        'do_first': [],      # Urgent & Important
        'schedule': [],      # Important but Not Urgent
        'delegate': [],      # Urgent but Not Important
        'eliminate': []      # Neither Urgent nor Important
    }

    for task_id, task in task_dict.items():
        # Determine urgency based on due date
        try:
            due_date = date.fromisoformat(task.get('duedate', ''))
            days_until_due = (due_date - today).days
            is_urgent = days_until_due <= 3  # Within 3 days is urgent
        except:
            is_urgent = False  # If no valid date, assume not urgent

        # Determine importance based on importance score
        importance_score = task.get('importance', 5)
        is_important = importance_score >= 7  # 7+ is important

        # Categorize the task
        task_data = {
            'id': task_id,
            'title': task.get('title', f'Task {task_id}'),
            'duedate': task.get('duedate', ''),
            'importance': importance_score,
            'estimatedhours': task.get('estimatedhours', 0),
            'dependencies': task.get('dependencies', [])
        }

        if is_urgent and is_important:
            matrix['do_first'].append(task_data)
        elif not is_urgent and is_important:
            matrix['schedule'].append(task_data)
        elif is_urgent and not is_important:
            matrix['delegate'].append(task_data)
        else:
            matrix['eliminate'].append(task_data)

    return matrix
