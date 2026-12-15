from django.db import models

# Create your models here.

class Course(models.Model):

  name = models.CharField(max_length=20)

  def __str__(self):

    return self.name

  class Meta:

    verbose_name = 'Courses'

    verbose_name_plural = 'Courses'

class StudentDetails(models.Model):

  name = models.CharField(max_length=50)

  roll_number = models.CharField(max_length=8)

  course = models.ForeignKey('Course',on_delete=models.PROTECT)

  age = models.SmallIntegerField()

  place = models.CharField(max_length=50)

  def __str__(self):
      
      return self.name
  
  class Meta:
  
    verbose_name = 'Student Details'
  
    verbose_name_plural = 'Student Details'

