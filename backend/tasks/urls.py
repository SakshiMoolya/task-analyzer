from django.urls import path
from . import views

urlpatterns = [
    path('add-task/', views.add_task, name='add_task'),
    path('get-tasks/', views.get_tasks, name='get_tasks'),
    path('analyze/', views.task_analyze, name='task_analyze'),
    path('suggest-top-3/', views.suggest_top_3, name='suggest_top_3'),
    path('matrix/', views.eisenhower_matrix, name='eisenhower_matrix'),
    path('dependencies-graph/', views.dependencies_graph, name='dependencies_graph'),
]
