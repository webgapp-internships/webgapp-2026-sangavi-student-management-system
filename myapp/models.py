from django.db import models

# Create your models here.
class Studentrecord(models.Model):
    studentname=models.CharField(max_length=200)
    clgname=models.CharField(max_length=200)
    department=models.CharField(max_length=200)
    rollno=models.CharField(max_length=200)

class Employeerecord(models.Model):
    Employeename=models.CharField(max_length=200)
    Employeeid=models.IntegerField(default=0)
    designation=models.CharField(max_length=200)
    salary=models.IntegerField(default=0)
