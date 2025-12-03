from __future__ import annotations

from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from .forms import LoginForm, RegistrationForm
from .models import Student


def register_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            student: Student = form.save(commit=False)
            student.password = make_password(form.cleaned_data["password"])
            student.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect("login")
    else:
        form = RegistrationForm()
    return render(request, "students/register.html", {"form": form})


def login_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            try:
                student = Student.objects.get(email=email)
            except Student.DoesNotExist:
                messages.error(request, "Invalid email or password.")
            else:
                if check_password(password, student.password):
                    request.session["student_id"] = student.id
                    request.session["student_name"] = student.name
                    return redirect("dashboard")
                messages.error(request, "Invalid email or password.")
    else:
        form = LoginForm()
    return render(request, "students/login.html", {"form": form})


def dashboard_view(request: HttpRequest) -> HttpResponse:
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("login")
    name = request.session.get("student_name", "Student")
    return render(request, "students/dashboard.html", {"name": name})


def logout_view(request: HttpRequest) -> HttpResponse:
    request.session.flush()
    return redirect("login")


