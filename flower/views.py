from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import FlowerForm
from .models import Flower


def flower_list(request):
    flowers = Flower.objects.select_related("category").prefetch_related("tags")
    return render(request, "flower/list.html", {"flowers": flowers})


def detail(request, slug):
    flower = get_object_or_404(
        Flower.objects.select_related("category").prefetch_related("tags"), slug=slug
    )
    return render(request, "flower/detail.html", {"flower": flower})


@login_required
def create(request):
    form = FlowerForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        flower = form.save()
        messages.success(request, "花卉資料已新增。")
        return redirect(flower)
    return render(request, "flower/form.html", {"form": form, "page_title": "新增花卉"})


@login_required
def edit(request, pk):
    flower = get_object_or_404(Flower, pk=pk)
    form = FlowerForm(request.POST or None, request.FILES or None, instance=flower)
    if request.method == "POST" and form.is_valid():
        flower = form.save()
        messages.success(request, "花卉資料已更新。")
        return redirect(flower)
    return render(request, "flower/form.html", {"form": form, "page_title": "編輯花卉"})


@login_required
@require_POST
def delete(request, pk):
    flower = get_object_or_404(Flower, pk=pk)
    flower.delete()
    messages.success(request, "花卉資料已刪除。")
    return redirect("flowers:list")
