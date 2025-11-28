from rest_framework import serializers
from .models import Task, TaskFeedback

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

class TaskAnalyzeSerializer(serializers.Serializer):
    tasks = serializers.ListField(child=serializers.DictField())
    strategy = serializers.CharField(default='smart_balance', required=False)

class TaskFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskFeedback
        fields = '__all__'
