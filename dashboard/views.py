from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from records.models import Record

# Create your views here.

class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = Record.objects.filter(is_deleted=False)

        # Summary
        total_income = records.filter(type = 'income').aggregate(total = Sum('amount'))['total'] or 0
        total_expense = records.filter(type = 'expense').aggregate(total = Sum('amount'))['total'] or 0

        summary ={
            "totalIncome" : total_income,
            "totalExpense" : total_expense,
            "netBalance" : total_income - total_expense,
            "totalRecords" : records.count()
        }

        # Category totals
        category_totals = {
            "income" : list(
                records.filter(type = 'income')
                .values('category')
                .annotate(total = Sum('amount'), count = Count('id'))
            ),
            "expenses" : list(
                records.filter(type = 'expense')
                .values('category')
                .annotate(total = Sum('amount'), count = Count('id'))
            )
        }

        # Monthly trends
        monthly_trends = list(
            records.annotate(month = TruncMonth('date'))
            .values('month', 'type')
            .annotate(total = Sum('amount'))
            .order_by('-month')
        )

        # Recent activity
        recent_activity = list(
            records.order_by('-created_at')[:10]
            .values('id', 'amount', 'type', 'category', 'date')
        )

        return Response({
            "summary" : summary,
            "categoryTotals" : category_totals,
            "monthlyTrends" : monthly_trends,
            "recentActivity" : recent_activity
        })