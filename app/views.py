from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAuthenticated

# Create your views here.

from .models import StudentDetails,Course

from .serializers import StudentDetailsSerializer,CourseSerializer

class StudentListCreateView(APIView):

  serializer_class = StudentDetailsSerializer

  authentication_classes = [TokenAuthentication]

  def get_permissions(self):
  
      permissions = []
  
      if self.request.method == 'POST':
  
        permissions = [IsAuthenticated]
  
      return [permission() for permission in permissions]

  def get(self,request,*args,**kwargs):

     students = StudentDetails.objects.all()

     serializer = self.serializer_class(students,many=True)

     return Response(serializer.data,status=200)

  def post(self,request,*args,**kwargs):

     serializer = self.serializer_class(data = request.data)

     if serializer.is_valid():

        serializer.save()

        data = {'msg':'Student Details Created'}

        return Response(data,status=201)

     return Response(serializer.error,status=401)

class StudentRetrieveUpdateDestroyView(APIView):

  serializer_class = StudentDetailsSerializer
   
  authentication_classes = [TokenAuthentication]
   
  def get_permissions(self):
     
    permissions = []
     
    if self.request.method == ['PATCH','DELETE']:
     
      permissions = [IsAuthenticated]
     
      return [permission() for permission in permissions]

  def get(self,request,*args,**kwargs):

    id = kwargs.get('id')
       
    students = StudentDetails.objects.get(id=id)
       
    serializer = self.serializer_class(students)
       
    return Response(serializer.data,status=200)

  def patch(self,request,*args,**kwargs):

    id = kwargs.get('id')

    students = StudentDetails.objects.get(id=id)

    serializer = self.serializer_class(data=request.data,instance=students,partial = True)
       
    if serializer.is_valid():
        
      serializer.save()
       
      data = {'msg':'Student Details updated successfully'}
       
      return Response(data,status=200)
       
    return Response(serializer.errors,status=400)

  def delete(self,request,*args,**kwargs):

    id = kwargs.get('id')

    student = StudentDetails.objects.get(id=id)

    student.delete()

    data = {'msg':'Student Details deleted successfully'}

    return Response(data,status=204)

class CourseListCreateView(APIView):

  serializer_class = CourseSerializer

  authentication_classes = [TokenAuthentication]

  def get_permissions(self):
  
      permissions = []
  
      if self.request.method == 'POST':
  
        permissions = [IsAuthenticated]
  
      return [permission() for permission in permissions]

  def get(self,request,*args,**kwargs):

     course = Course.objects.all()

     serializer = self.serializer_class(course,many=True)

     return Response(serializer.data,status=200)

  def post(self,request,*args,**kwargs):

     serializer = self.serializer_class(data = request.data)

     if serializer.is_valid():

        serializer.save()

        data = {'msg':'Course Created'}

        return Response(data,status=201)

     return Response(serializer.error,status=401)

class CourseRetrieveUpdateDestroyView(APIView):

  serializer_class = CourseSerializer
   
  authentication_classes = [TokenAuthentication]
   
  def get_permissions(self):
     
    permissions = []
     
    if self.request.method == ['PATCH','DELETE']:
     
      permissions = [IsAuthenticated]
     
      return [permission() for permission in permissions]

  def get(self,request,*args,**kwargs):

    id = kwargs.get('id')
       
    course = Course.objects.get(id=id)
       
    serializer = self.serializer_class(course)
       
    return Response(serializer.data,status=200)

  def patch(self,request,*args,**kwargs):

    id = kwargs.get('id')

    course = Course.objects.get(id=id)

    serializer = self.serializer_class(data=request.data,instance=course,partial = True)
       
    if serializer.is_valid():
        
      serializer.save()
       
      data = {'msg':'Course updated successfully'}
       
      return Response(data,status=200)
       
    return Response(serializer.errors,status=400)

  def delete(self,request,*args,**kwargs):

    id = kwargs.get('id')

    course = Course.objects.get(id=id)

    course.delete()

    data = {'msg':'Course deleted successfully'}

    return Response(data,status=204)