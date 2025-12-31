import csv

from django.http import HttpResponse
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet

from .filters import EmployeeFilter
from .models import Employee
from .pagination import EmployeePagination
from .serializers import EmployeeSerializer


@extend_schema_view(
    list=extend_schema(
        summary="List employees",
        description="Retrieve employees with filtering, search, ordering, and pagination"
    ),
    create=extend_schema(summary="Create employee"),
    retrieve=extend_schema(summary="Get employee by ID"),
    update=extend_schema(summary="Update employee"),
    destroy=extend_schema(summary="Delete employee"),
    partial_update=extend_schema(summary="Partially update employee"),
    export_csv=extend_schema(summary="Export employees as CSV"),
)
class EmployeeViewSet(ModelViewSet):
    queryset = Employee.objects.all().order_by('id')
    serializer_class = EmployeeSerializer
    pagination_class = EmployeePagination
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_class = EmployeeFilter
    search_fields = ['name']
    ordering_fields = ['name', 'age', 'department']
    ordering = ['id']

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.query_params.get('department')
        search = self.request.query_params.get('search')

        if department:
            queryset = queryset.filter(department=department)

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset

    @action(detail=False, methods=['get'])
    def export_csv(self, request):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="employees.csv"'

        writer = csv.writer(response)
        writer.writerow(['ID', 'Name', 'Email', 'Age', 'Department'])

        for emp in self.get_queryset():
            writer.writerow([emp.id, emp.name, emp.email, emp.age, emp.department])

        return response
