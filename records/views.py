from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Record
from .serializers import RecordSerializer
from rest_framework.permissions import IsAuthenticated
from core.permissions import IsAdmin, IsAnalystOrAdmin



# Create your views here.
class RecordViewSet(ModelViewSet):
    serializer_class = RecordSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Record.objects.filter(is_deleted = False)

        # Filtering
        type = self.request.query_params.get('type')
        category = self.request.query_params.get('category')
        start_date = self.request.query_params.get('startDate')
        end_date = self.request.query_params.get('endDate')

        if type:
            queryset = queryset.filter(type = type)
        if category:
            queryset = queryset.filter(category = category)
        if start_date and end_date:
            queryset = queryset.filter(date__range = [start_date, end_date])

        return queryset

    def perform_create(self, serializer):
        serializer.save(created_by = self.request.user)

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update']:
            return [IsAnalystOrAdmin()]
        elif self.action == 'destroy':
            return [IsAdmin()]
        return super().get_permissions()

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()