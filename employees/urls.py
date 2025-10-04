from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('payroll/pdf/<int:month>/<int:year>/', views.export_payroll_pdf, name='export_payroll_pdf'),
    path('payroll/excel/<int:month>/<int:year>/', views.export_payroll_excel, name='export_payroll_excel'),
]
