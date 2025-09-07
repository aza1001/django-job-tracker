import django_filters
from django.db.models import Q
from .models import Job

class OrderFilter(django_filters.FilterSet):
    company = django_filters.CharFilter(lookup_expr='icontains', label="Company")
    position = django_filters.CharFilter(lookup_expr='icontains', label="Position")
    status = django_filters.ChoiceFilter(
        choices=Job._meta.get_field('status').choices,
        label="Status"
    )
    date_applied = django_filters.DateFilter(
        field_name='date_applied',
        lookup_expr='exact',
        label='Date Applied'
    )

    class Meta:
        model = Job
        fields = ['company', 'position', 'status', 'date_applied']
