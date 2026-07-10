from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import StudentForm
from .models import Student


def student_list(request):
    return render(request, "students/list.html", {"students": Student.objects.all()})


@login_required
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "示範學生資料已新增。")
        return redirect("students:list")
    return render(request, "students/form.html", {"form": form, "page_title": "新增示範學生"})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "示範學生資料已更新。")
        return redirect("students:list")
    return render(request, "students/form.html", {"form": form, "page_title": "編輯示範學生"})


@login_required
@require_POST
def student_delete(request, pk):
    get_object_or_404(Student, pk=pk).delete()
    messages.success(request, "示範學生資料已刪除。")
    return redirect("students:list")
