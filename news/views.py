from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import NewsForm
from .models import NewsUnit


staff_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_active and user.is_staff
)


def index(request):
    page = Paginator(NewsUnit.objects.filter(enabled=True), 8).get_page(
        request.GET.get("page")
    )
    return render(request, "news/index.html", {"page_obj": page})


def detail(request, pk):
    unit = get_object_or_404(NewsUnit, pk=pk, enabled=True)
    NewsUnit.objects.filter(pk=unit.pk).update(press=F("press") + 1)
    unit.refresh_from_db(fields=["press"])
    return render(request, "news/detail.html", {"unit": unit})


@staff_required
def manage(request):
    page = Paginator(NewsUnit.objects.all(), 10).get_page(request.GET.get("page"))
    return render(request, "news/manage.html", {"page_obj": page})


@staff_required
def create(request):
    form = NewsForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        unit = form.save(commit=False)
        unit.nickname = request.user.get_username()
        unit.save()
        messages.success(request, "新聞已新增。")
        return redirect("news:manage")
    return render(request, "news/form.html", {"form": form, "page_title": "新增新聞"})


@staff_required
def edit(request, pk):
    unit = get_object_or_404(NewsUnit, pk=pk)
    form = NewsForm(request.POST or None, instance=unit)
    if request.method == "POST" and form.is_valid():
        unit = form.save(commit=False)
        unit.nickname = request.user.get_username()
        unit.save()
        messages.success(request, "新聞已更新。")
        return redirect("news:manage")
    return render(request, "news/form.html", {"form": form, "page_title": "編輯新聞"})


@staff_required
@require_POST
def delete(request, pk):
    unit = get_object_or_404(NewsUnit, pk=pk)
    unit.delete()
    messages.success(request, "新聞已刪除。")
    return redirect("news:manage")
