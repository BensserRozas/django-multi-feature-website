from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import RegistrationForm


class PortfolioLoginView(LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True


def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "帳號建立完成，請登入。")
        return redirect("accounts:login")
    return render(request, "registration/register.html", {"form": form})


@login_required
def profile(request):
    return render(request, "registration/profile.html")


def page_count(request):
    count = int(request.COOKIES.get("portfolio_page_count", "0")) + 1
    response = render(request, "labs/cookie_session.html", {"page_count": count})
    response.set_cookie(
        "portfolio_page_count",
        count,
        max_age=24 * 60 * 60,
        httponly=True,
        samesite="Lax",
    )
    return response


@require_POST
def vote(request):
    if request.session.get("portfolio_voted"):
        messages.info(request, "這個 Session 已投過票。")
    else:
        request.session["portfolio_voted"] = True
        messages.success(request, "投票已記錄在 Session。")
    return redirect("labs:cookie-session")
