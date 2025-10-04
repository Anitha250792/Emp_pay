from django.db import models
from django.utils import timezone

# -----------------------------
# Employee Model
# -----------------------------
class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=50)
    salary_per_day = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# -----------------------------
# Attendance Model
# -----------------------------
class Attendance(models.Model):
    STATUS_CHOICES = (
        ('P', 'Present'),
        ('A', 'Absent'),
    )
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('employee', 'date')  # Prevent duplicate attendance for same day

    def __str__(self):
        return f"{self.employee} - {self.date} - {self.status}"


# -----------------------------
# Payroll Model
# -----------------------------
class Payroll(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='payrolls')
    month = models.DateField(help_text="Use first day of the month")
    total_days = models.PositiveIntegerField()
    present_days = models.PositiveIntegerField()
    salary = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        unique_together = ('employee', 'month')  # Only one payroll per employee per month
        ordering = ['-month']

    def __str__(self):
        return f"{self.employee} - {self.month.strftime('%B %Y')}"
