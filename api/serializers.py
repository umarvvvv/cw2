from rest_framework import serializers
from .models import Project, Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ('owner',)

    def validate(self, attrs):
        is_done = attrs.get('is_done', False)
        description = attrs.get('description', '')

        if is_done and not description:
            raise serializers.ValidationError("Нельзя закрыть задачу без описания.")
        return attrs

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'title', 'created_at']

class ProjectDetailSerializer(serializers.ModelSerializer):
    tasks_count = serializers.IntegerField(source='tasks.count', read_only=True)
    done_tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ['id', 'title', 'created_at', 'tasks_count', 'done_tasks_count']

    def get_done_tasks_count(self, obj):
        return obj.tasks.filter(is_done=True).count()
