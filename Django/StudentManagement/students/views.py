from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import StudentForm
from .models import Student


def home(request):
    return render(request, "home.html", {"total_students": Student.objects.count()})


def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        filters = Q(name__icontains=query) | Q(email__icontains=query) | Q(course__icontains=query)
        if query.isdigit():
            filters |= Q(roll_no=int(query))
        students = students.filter(filters)
    return render(request, "students/student_list.html", {"students": students, "query": query})


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student.name} was added successfully.")
            return redirect("students:list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form, "page_title": "Add student", "button_text": "Add student"})


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            updated_student = form.save()
            messages.success(request, f"{updated_student.name}'s details were updated.")
            return redirect("students:list")
    else:
        form = StudentForm(instance=student)
    return render(request, "students/student_form.html", {"form": form, "page_title": "Update student", "button_text": "Save changes", "student": student})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"{name} was deleted successfully.")
        return redirect("students:list")
    return render(request, "students/student_confirm_delete.html", {"student": student})
