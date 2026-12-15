from django.urls import path

from . import views

urlpatterns = [

  path('student/',views.StudentListCreateView.as_view()),

  path('student/<int:id>',views.StudentRetrieveUpdateDestroyView.as_view()),

  path('course/',views.CourseListCreateView.as_view()),

  path('course/<int:id>',views.CourseRetrieveUpdateDestroyView.as_view()),
]