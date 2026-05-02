from rest_framework import serializers
from .models import Record

class RecordSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Record
        fields = '__all__'
        read_only_fields = ['created_by', 'is_deleted']
        