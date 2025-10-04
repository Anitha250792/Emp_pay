from django.contrib import admin
from .models import Employee, Attendance, Payroll

# -----------------------------
# Employee Admin
# -----------------------------
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'position', 'salary_per_day')
    search_fields = ('first_name', 'last_name', 'email', 'position')
    list_filter = ('position',)
    ordering = ('first_name',)
    # Optional: add readonly fields if needed
    readonly_fields = ()

# -----------------------------
# Attendance Admin
# -----------------------------
@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('employee', 'date', 'status')
    list_filter = ('status', 'date')
    search_fields = ('employee__first_name', 'employee__last_name')
    ordering = ('-date',)

# -----------------------------
# Payroll Admin
# -----------------------------
@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ('employee', 'month', 'total_days', 'present_days', 'salary')
    list_filter = ('month',)
    search_fields = ('employee__first_name', 'employee__last_name')
    ordering = ('-month',)
    readonly_fields = ('total_days', 'present_days', 'salary')  # Payroll calculated automatically
