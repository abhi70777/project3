from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

def employee(request):
    employees = [
        {"name": "Ajay", "job": "Manager", "salary": 50000, "full_time": True},
        {"name": "Vineeth", "job": "Developer", "salary": 45000, "full_time": True},
        {"name": "Sudheesh", "job": "Designer", "salary": 40000, "full_time": False},
        {"name": "Hari", "job": "Tester", "salary": 35000, "full_time": False},
        {"name": "Abhi", "job": "HR", "salary": 42000, "full_time": True},
    ]

    return render(request, 'employee.html', {'employees': employees})
