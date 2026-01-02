from django.shortcuts import render,get_object_or_404 
from django.http import JsonResponse
from students.models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view  # it for get/post/put/delete req

# for class based views
from rest_framework.views import APIView  # it used for classbased views
from employees.models import Employee
from .serializers import EmployeeSerializer
from django.http import Http404

# for mixins and generics
from rest_framework import mixins , generics

# for viewSets
from rest_framework import viewsets

# for nested serializers
from blogs.models import Blog,Comment
from blogs.serializers import BlogSerializer,CommentSerializer

# pagination (custom)
from .pagination import CustomPagination

# filters 
from employees.filters import EmployeeFilter
from rest_framework.filters import SearchFilter,OrderingFilter


# Create your views here.

# # create a static view
# def studentView(req):
#     students={
#         'id':1,
#         'name':'John Doe',
#         'class':'Computer Science',
#     }
#     return JsonResponse(students)


# if i write below code for dynamic get data from the model then i get an error
# :-In order to allow non-dict objects to be serialized set the safe parameter to False.
# # provide the dynamic data
# def studentView(req):
#     students=Student.objects.all()
#     print(students)
    # return JsonResponse(students)
    # return JsonResponse(students,safe=False) # if i add safe=False then also i get an error 
    # because we get an queryset , we have to convert it into a list

# # how? (basic method without using serializer)
# def studentView(req):
#     students=Student.objects.all()
#     students_list=list(students.values())
#     print(students_list)
#     return JsonResponse(students_list,safe=False)

# # with the use of serializer ( simply if we have to work on GET Request)
# @api_view(['GET'])
# def studentView(req):
#     if req.method == 'GET':
#         students=Student.objects.all()

#         # I pass the query into the serializer ( i also specified many=True ( beacause more than one students))
#         serializer=StudentSerializer(students,many=True)

#         print(serializer)
#         print(serializer.data)

#         return Response(serializer.data,status=status.HTTP_200_OK) 

# Here we have defined the view function for both get and post request
@api_view(['GET','POST'])
def studentView(req):
    # Here if our req is GET in this case perform below operations
    if req.method == 'GET':
        students=Student.objects.all()

        # I pass the query into the serializer ( i also specified many=True ( beacause more than one students))
        serializer=StudentSerializer(students,many=True)

        print(serializer)
        print(serializer.data)

        return Response(serializer.data,status=status.HTTP_200_OK) 
    
    # here if our req is POST in this case perform below operations
    elif req.method == 'POST':

        # Here we are get the requested data and passed into the serializer object
        serializer=StudentSerializer(data=req.data)

        # Then we are validating the serializer object
        # If it is valid then we are saved inside the model
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



# In below function we are performing a operations on the specific student
@api_view(['GET','PUT','DELETE'])
def studentDetailView(req,pk):

    # first we are getting the details of the specific pk value student
    try:
        student=Student.objects.get(pk=pk)
 
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    # Now if the request is GET then we are returning the data of the student
    if req.method == 'GET':
        serializer=StudentSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)
    

    # Now if the request is PUT means we want to update the student data
    # In that case we are taking request data from the user
    # then we are passing to seria lzier and if it is valid then we are stored into the database
    # and if it is not valid then we will throw an error message
    elif req.method == 'PUT':
        serializer=StudentSerializer(student,data=req.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)

        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    
    # here now if we want to delete our object
    elif req.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



# # class based views for serializer 
# class Employees(APIView):

#     def get(self,req):
#         employees=Employee.objects.all()
#         serializers=EmployeeSerializer(employees,many=True)
#         return Response(serializers.data,status=status.HTTP_200_OK)

#     def post(self,req):
#         serializer=EmployeeSerializer(data=req.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)

#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    


# # now we can define a class for getting particular employee using it's pk

# class EmployeesDetail(APIView):

#     # here in this function we return the req object for given pk
#     def get_object(self,pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404
        
#     def get(self,req,pk):
#         employee=self.get_object(pk)
#         serializer=EmployeeSerializer(employee)
#         return  Response(serializer.data,status=status.HTTP_200_OK)
    
#     def put(self,req,pk):
#         employee=self.get_object(pk)

#         serializer=EmployeeSerializer(employee,data=req.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)

#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self,req,pk):
#         employee=self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)



# # mixins code :-

# # mixins.ListModelMixin : for fetching the object
# # mixins.CreateModelMixin : for creating the object
# class Employees(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset=Employee.objects.all()
#     serializer_class=EmployeeSerializer

#     def get(self,req):
#         return self.list(req)

#     def post(self,req):
#         return self.create(req)
    
# class EmployeesDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset=Employee.objects.all()
#     serializer_class=EmployeeSerializer

#     def get(self,req,pk):
#         return self.retrieve(req,pk)
    
#     def put(self,req,pk):
#         return self.update(req,pk)
    
#     def delete(self,req,pk):
#         return self.destroy(req,pk) 



# generics

class Employees(generics.ListAPIView,generics.CreateAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer

# class EmployeesDetail(generics.RetrieveAPIView,generics.UpdateAPIView,generics.DestroyAPIView):
#     queryset=Employee.objects.all()
#     serializer_class=EmployeeSerializer
#     lookup_field='pk'

# this is simple then above 
#  here we have included all the functionalities of above using simple import generixs.RetrieveUpdateDestroyAPIView
class EmployeesDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field='pk'



# # ViewSets:-

# class EmployeeViewset(viewsets.ViewSet): 
#     def list(self,req):
#         queryset=Employee.objects.all()
#         serializer=EmployeeSerializer(queryset,many=True)
#         return Response(serializer.data) 
    
#     def create(self,req):
#         serializer=EmployeeSerializer(data=req.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
        
#         return Response(serializer.errors)
    

#     def retrieve(self,req,pk=None):
#         employee=get_object_or_404(Employee,pk=pk)
#         serializer=EmployeeSerializer(employee)
#         return Response(serializer.data,status=status.HTTP_200_OK)

#     def update(self,req,pk=None):
#         employee=get_object_or_404(Employee,pk=pk)
#         serializer=EmployeeSerializer(employee,data=req.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)

#     def delete(self,req,pk=None):
#         employee=get_object_or_404(Employee,pk=pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)



# # viewsets.modelViewSet :- in this we have to write smaller syntax to perform stand crud oper
# class EmployeeViewset(viewsets.ModelViewSet):
#     queryset=Employee.objects.all()
#     serializer_class=EmployeeSerializer



# viewsets.modelViewSet :- in this we have to write smaller syntax to perform stand crud oper
class EmployeeViewset(viewsets.ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer

    # For Pagination
    pagination_class=CustomPagination

    #  For Applying a default filter
    # filterset_fields = ['designation']

    # For applying a custom filter
    filterset_class=EmployeeFilter



## nested SErializers2
class BlogView(generics.ListCreateAPIView,generics.DestroyAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer

class CommentView(generics.ListCreateAPIView):
    queryset=Comment.objects.all()  
    serializer_class=CommentSerializer


class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    lookup_field='pk'

class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    lookup_field='pk'


# For Search Filter
class BlogView(generics.ListCreateAPIView,generics.DestroyAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    # filter_backends=[SearchFilter]
    # search_fields=['blog_title']
    search_fields=['^blog_title'] # data startswith....

    filter_backends=[SearchFilter,OrderingFilter]
    ordering_fields=['id']
