import django_filters
from .models import Employee

class EmployeeFilter(django_filters.FilterSet):

# :- use case:-1 -> Filter Employees by designation
# - criteria : Retrive all employees with designation 'software Engineer'
    designation= django_filters.CharFilter(field_name='designation',lookup_expr='iexact')

# :- Use Case:-2 -> Filter Employees by name
# - criteria : Retrive all employees with name 'John'
    emp_name=django_filters.CharFilter(field_name='emp_name',lookup_expr='icontains')

# :- use case :- 3 ->Filter Employees by name
# - criteria :- retrive all employee with ids between 'EMP002' and 'EMP006'
    # id=django_filters.RangeFilter(field_name='id')

    # Creates for filter the emplyees based on the emp_id (which is charfield)
    # here below we have to specify the method :- (function based on which we want to filter data)
    # also we can specify the lables for labeling 
    id_min=django_filters.CharFilter(method='filter_by_id_range',label='From EMP ID')
    id_max=django_filters.CharFilter(method='filter_by_id_range',label='To EMP ID')
    
    class Meta:
        model=Employee
        # fields=['designation']  # i have only the designation field filter
        # fields=['designation','emp_name','id'] 
        fields=['designation','emp_name','id_min','id_max'] 

    # Define a function for filtering logic
    def filter_by_id_range(self,queryset,name,value):
        if name == 'id_min':
            return queryset.filter(emp_id__gte=value)
        elif name == 'id_max':
            return queryset.filter(emp_id__lte=value)
        
        return queryset 