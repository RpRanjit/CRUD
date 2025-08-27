from django.shortcuts import render, redirect, get_object_or_404
from .forms import EmployeeForm
from .models import Employee

# Create your views here.
def employee_form(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('list')
    else:
        form = EmployeeForm()
    return render(request, 'employee_register/form.html', {'form': form})
    
def employee_edit(request, id):
    employee =get_object_or_404(Employee, pk = id)
    if request.method == "POST":   
         form = EmployeeForm(request.POST, instance = employee)
         if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = EmployeeForm(instance = employee)
    return render(request, 'employee_register/form.html', {'form': form})

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_register/list.html', {'employees': employees})

def delete(request, id):
    employee = Employee.objects.get(pk = id)
    employee.delete()
    return redirect('list')