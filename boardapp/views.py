from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import redirect, render

from .forms import BoardPostForm
from .models import BoardUnit


def post_list(request):
    page = Paginator(BoardUnit.objects.all(), 5).get_page(request.GET.get("page"))
    return render(request, "boardapp/post_list.html", {"page_obj": page})


def post_create(request):
    form = BoardPostForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "留言已送出。")
        return redirect("board:list")
    return render(request, "boardapp/post_form.html", {"form": form})
