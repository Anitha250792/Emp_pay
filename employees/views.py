from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee, Attendance, Payroll
from datetime import datetime
import pandas as pd
from io import BytesIO
from xhtml2pdf import pisa
from django.template.loader import get_template


def home(request):
    """
    Dashboard view showing payroll summary for the current month.
    """
    now = datetime.now()
    month = now.month
    year = now.year

    employees = Employee.objects.all()
    payroll_data = []

    # Total working days (based on distinct attendance dates)
    total_days = Attendance.objects.filter(date__month=month, date__year=year).values("date").distinct().count()

    total_present_days = 0
    total_salary_amount = 0

    for emp in employees:
        # Count present days for this employee
        present_days = Attendance.objects.filter(
            employee=emp,
            date__month=month,
            date__year=year,
            status="P"
        ).count()

        salary = emp.salary_per_day * present_days
        total_present_days += present_days
        total_salary_amount += salary

        payroll_data.append({
            "employee": emp,
            "present_days": present_days,
            "total_days": total_days,
            "salary": salary
        })

        # Save payroll record (update or create)
        Payroll.objects.update_or_create(
            employee=emp,
            month=datetime(year, month, 1),
            defaults={
                "total_days": total_days,
                "present_days": present_days,
                "salary": salary
            }
        )

    context = {
        "payroll_data": payroll_data,
        "month": month,
        "year": year,
        "total_employees": len(employees),
        "total_present_days": total_present_days,
        "total_salary_amount": total_salary_amount
    }
    return render(request, "employees/dashboard.html", context)


def export_payroll_pdf(request, month, year):
    """
    Export payroll data for a specific month and year as PDF.
    """
    payroll = Payroll.objects.filter(month__month=month, month__year=year)

    if not payroll.exists():
        return HttpResponse(f"No payroll data found for {month}/{year}", status=404)

    try:
        template = get_template("employees/dashboard_pdf.html")
        html = template.render({"payroll_data": payroll, "month": month, "year": year})

        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="Payroll_{month}_{year}.pdf"'

        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:
            return HttpResponse("Error generating PDF. Check your template.", status=500)

        return response

    except Exception as e:
        return HttpResponse(f"Server error: {e}", status=500)


def export_payroll_excel(request, month, year):
    """
    Export payroll data for a specific month and year as Excel.
    """
    payroll = Payroll.objects.filter(month__month=month, month__year=year)

    if not payroll.exists():
        return HttpResponse(f"No payroll data found for {month}/{year}", status=404)

    try:
        data = []
        for p in payroll:
            data.append({
                "Employee": f"{p.employee.first_name} {p.employee.last_name}",
                "Total Days": p.total_days,
                "Present Days": p.present_days,
                "Salary": float(p.salary),
            })

        df = pd.DataFrame(data)
        buffer = BytesIO()

        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Payroll")

        buffer.seek(0)
        response = HttpResponse(
            buffer,
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = f'attachment; filename="Payroll_{month}_{year}.xlsx"'
        return response

    except Exception as e:
        return HttpResponse(f"Excel export failed: {e}", status=500)
