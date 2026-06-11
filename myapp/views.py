from django.shortcuts import redirect, render
from .models import *
# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')
def home(request):
    return render(request,'home.html')

def table(request):
    students = Studentrecord.objects.all()
    print(students)
    for student in students:
        print(student.studentname)
    return render(request,'table.html', {'students': students})

def table1(request):
    employees = Employeerecord.objects.all()
    print(employees)
    for employee in employees:
        print(employee.Employeename)
    return render(request,'table1.html', {'employees': employees})

def create(request):
    if request.method=='POST':
        studentname=request.POST.get('studentname')
        college=request.POST.get('college')
        department=request.POST.get('department')
        rollnumber=request.POST.get('rollnumber')
        data=Studentrecord.objects.create(studentname=studentname,clgname=college,department=department,rollno=rollnumber)
        data.save()
        return redirect('table')
    return render(request,'create.html')

def create1(request):
    if request.method=='POST':
        Employeename=request.POST.get('Employeename')
        Employeeid=request.POST.get('Employeeid')
        designation=request.POST.get('designation')
        salary=request.POST.get('salary')
        data=Employeerecord.objects.create(Employeename=Employeename,Employeeid=Employeeid,designation=designation,salary=salary)
        data.save()
        return redirect('table1')
    return render(request,'create1.html')


def edit(request, id):
    student = Studentrecord.objects.filter(id=id)
    if request.method == 'POST':
        studentname = request.POST.get('studentname')
        college = request.POST.get('college')
        department = request.POST.get('department')
        rollnumber = request.POST.get('rollnumber')
        data=Studentrecord.objects.filter(id=id).update(studentname=studentname,clgname=college,department=department,rollno=rollnumber)
        return redirect('table')
    return render(request, 'edit.html', {'student': student})

def delete(request,id):
    Studentrecord.objects.filter(id=id).delete()
    return redirect('table')

def view(request, id):
    students = Studentrecord.objects.filter(id=id)
    return render(request, 'view.html', {'students': students})

def edit1(request, id):
    employees = Employeerecord.objects.filter(id=id)
    if request.method == 'POST':
        Employeename = request.POST.get('Employeename')
        Employeeid = request.POST.get('Employeeid')
        designation = request.POST.get('designation')
        salary = request.POST.get('salary')
        data=Employeerecord.objects.filter(id=id).update(Employeename=Employeename,Employeeid=Employeeid,designation=designation,salary=salary)
        return redirect('table1')
    return render(request, 'edit1.html', {'employees': employees})
                  

def delete1(request,id):
    Employeerecord.objects.filter(id=id).delete()
    return redirect('table1')

def view1(request, id):
    employees = Employeerecord.objects.filter(id=id)
    return render(request, 'view1.html', {'employees': employees})

