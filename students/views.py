from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
# Create your views here.

# # provide static data
# def students(req):
#     students=[
#         {'id':1,'name':'John Doe','age':12},
#     ]
#     return HttpResponse(students)

# provide the dynamic data
def students(req):
    students=Student.objects.all()
    return HttpResponse(students)