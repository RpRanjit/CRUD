from django.urls import path
from .views import employee_form, employee_list, employee_edit, delete
urlpatterns = [
    path('', employee_form, name='form'),
    path('<int:id>/', employee_edit, name='update'),
    path('delete/<int:id>/', delete, name="delete"),
    path('list/', employee_list, name= 'list')
]
