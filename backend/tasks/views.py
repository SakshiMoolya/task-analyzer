from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import date, timedelta
from .scoring import calculate_priority, generate_explanation, generate_dependency_graph, generate_eisenhower_matrix
from .serializers import TaskAnalyzeSerializer, TaskFeedbackSerializer
from .models import Task

@api_view(['POST'])
def task_analyze(request):
    serializer = TaskAnalyzeSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    tasks_data = serializer.validated_data['tasks']
    strategy = serializer.validated_data.get('strategy', 'smart_balance')
    today = date.today()

    task_dict = {task.get('id', str(i)): task for i, task in enumerate(tasks_data)}
    scored_tasks = []

    for task_data in tasks_data:
        score = calculate_priority(task_data, today, task_dict, strategy)
        explanation = generate_explanation(task_data, score, strategy)
        scored_tasks.append({
            **task_data,
            'priority_score': score,
            'explanation': explanation
        })

    scored_tasks.sort(key=lambda x: x['priority_score'], reverse=True)
    return Response({'tasks': scored_tasks})

@api_view(['GET'])
def task_suggest(request):
    demo_tasks = [
        {'id': '1', 'title': 'Fix login bug', 'duedate': '2025-11-30', 'estimatedhours': 3, 'importance': 8, 'dependencies': []},
        {'id': '2', 'title': 'Update UI', 'duedate': '2025-12-05', 'estimatedhours': 8, 'importance': 6, 'dependencies': ['1']},
        {'id': '3', 'title': 'Write tests', 'duedate': (date.today() - timedelta(days=1)).isoformat(), 'estimatedhours': 2, 'importance': 9, 'dependencies': []},
    ]
    today = date.today()
    task_dict = {t['id']: t for t in demo_tasks}

    scored_tasks = []
    for task_data in demo_tasks:
        score = calculate_priority(task_data, today, task_dict)
        explanation = generate_explanation(task_data, score, 'smart_balance')
        scored_tasks.append({**task_data, 'priority_score': score, 'explanation': explanation})

    scored_tasks.sort(key=lambda x: x['priority_score'], reverse=True)
    top_3 = scored_tasks[:3]

    return Response({
        'top_tasks': top_3,
        'message': f"Top 3 tasks for today ({today.strftime('%Y-%m-%d')})"
    })

@api_view(['POST'])
def submit_feedback(request):
    serializer = TaskFeedbackSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    serializer.save()
    return Response({'message': 'Feedback submitted successfully'}, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def dependency_graph(request):
    """Generate dependency graph visualization data"""
    serializer = TaskAnalyzeSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    tasks_data = serializer.validated_data['tasks']
    task_dict = {task.get('id', str(i)): task for i, task in enumerate(tasks_data)}

    graph_data = generate_dependency_graph(task_dict)

    return Response(graph_data)

@api_view(['POST'])
def eisenhower_matrix(request):
    """Generate Eisenhower Matrix data"""
    serializer = TaskAnalyzeSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    tasks_data = serializer.validated_data['tasks']
    task_dict = {task.get('id', str(i)): task for i, task in enumerate(tasks_data)}

    matrix_data = generate_eisenhower_matrix(task_dict)

    return Response(matrix_data)

@api_view(['POST'])
def add_task(request):
    """Add a new task"""
    serializer = TaskSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    task = serializer.save()
    return Response(TaskSerializer(task).data, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def get_tasks(request):
    """Get all tasks"""
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response({'tasks': serializer.data})

@api_view(['GET'])
def suggest_top_3(request):
    """Suggest top 3 tasks for today"""
    return task_suggest(request)

@api_view(['POST'])
def dependencies_graph(request):
    """Generate dependency graph visualization data"""
    return dependency_graph(request)
