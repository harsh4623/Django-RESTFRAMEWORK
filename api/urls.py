from django.urls import path,include
from . import views

# for viewsets we have to import routers
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('employees',views.EmployeeViewset,basename='employee')

# we not have to explicitly specified the urls for the app


urlpatterns=[
    path('students/',views.studentView),
    path('students/<int:pk>/',views.studentDetailView), 

    # urls for class based views, mixins , geneics (uncomment it if run for below)
    # path('employees/',views.Employees.as_view()),
    # path('employees/<int:pk>/',views.EmployeesDetail.as_view()),

    path('',include(router.urls)),


    # for nested Serializers
    path('blogs/',views.BlogView.as_view()),
    path('comments/',views.CommentView.as_view()),
    path('blogs/<int:pk>/',views.BlogDetailView.as_view()),
    path('comments/<int:pk>/',views.CommentDetailView.as_view()),
] 
