from django.shortcuts import render, redirect
from .models import Employerdetails


def employerhomepage(request):
    return render(request, 'employerapp/employerhomepage.html')


def crudfunction(request):
    employees = Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html', {'employees': employees})


def crud_insert(request):
    if request.method == "POST":
        empid = request.POST.get('empid')
        empname = request.POST.get('empname')
        emploc = request.POST.get('emploc')
        empphone = request.POST.get('empphone')
        empemail = request.POST.get('empemail')

        Employerdetails.objects.create(
            empid=empid,
            empname=empname,
            emploc=emploc,
            empphone=empphone,
            empemail=empemail
        )

    return redirect('crudfunction')


def read_employee(request):
    employees = Employerdetails.objects.all()
    selected_emp = None

    if request.method == "POST":
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdetails.objects.filter(empid=read_empid).first()

    return render(request, 'employerapp/crud.html', {
        'employees': employees,
        'selected_emp': selected_emp
    })


def update_employee(request):
    employees = Employerdetails.objects.all()
    message = None
    selected_emp = None

    if request.method == "POST":
        empid = request.POST.get('empid')
        selected_emp = Employerdetails.objects.filter(empid=empid).first()

        if "fetch" in request.POST:
            # just display employee details
            pass

        elif "update" in request.POST and selected_emp:
            selected_emp.empname = request.POST.get('empname')
            selected_emp.emploc = request.POST.get('emploc')
            selected_emp.empphone = request.POST.get('empphone')
            selected_emp.empemail = request.POST.get('empemail')
            selected_emp.save()
            message = "Employee updated successfully"

    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "update_emp": selected_emp,
        "update_msg": message
    })


def delete_employee(request):
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdetails.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    employees = Employerdetails.objects.all()

    return render(request, 'employerapp/crud.html', {
        "employees": employees,
        "delete_msg": message
    })

def time1(request):
    return render(request, 'adminapp/time1.html')