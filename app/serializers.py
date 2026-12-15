from rest_framework import serializers

from .models import StudentDetails, Course

class CourseSerializer(serializers.ModelSerializer):

  class Meta:

    model = Course

    fields = '__all__'

class CourseField(serializers.PrimaryKeyRelatedField):

  def get_attribute(self,instance):

    return getattr(instance,self.source_attrs[0])

  def to_representation(self,value):

    return CourseField(value).data

class StudentDetailsSerializer(serializers.ModelSerializer):

  course = CourseField(queryset = Course.objects.all())

  class Meta:

    model = StudentDetails

    fields = '__all__'
