from django.contrib.auth.decorators import login_required
from django.urls import path

from apps.payroll import views

app_name = "payroll"
urlpatterns = [
    path("paie/elements/", views.items, name="items"),
    path("paie/salaires/", views.salaries, name="salaries"),
    path("paie/salaires/simulation/", views.simulate_sheet, name="simulate"),
    path("paie/salaires/lot/<uuid:pk>/", views.run_report, name="run"),
    path("paie/salaires/bulletin/<uuid:pk>/", views.payslip, name="payslip"),
    path("paie/salaires/bulletins/", views.payslips_print, name="payslips_print"),
    path("rh/rapports/<str:key>/", login_required(views.report), name="report"),
]
