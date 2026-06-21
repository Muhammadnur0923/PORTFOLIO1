from django.shortcuts import render, redirect, get_object_or_404
from .models import (
    Home,
    About,
    Resume,
    Portfolio,
    Portfolio_info,
    Skill,
    ContactInfo,
    SocialMedia,
    Profile,
    Category_portfolio,
)
from .forms import ContactForm


def index(request):

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("home")

    else:
        form = ContactForm()

    context = {
        "title": "Muhammadnur | Portfolio",

        "home": Home.objects.first(),
        "about": About.objects.first(),
        "resume": Resume.objects.first(),
        "contact_info": ContactInfo.objects.first(),
        "social": SocialMedia.objects.first(),
        "profile": Profile.objects.first(),
        "form": form,
        "portfolio1": Portfolio.objects.all(),
        "categories": Category_portfolio.objects.all(),
        "articles": Portfolio.objects.all(),
        "skills": Skill.objects.all(),
        "portfolio_info": Portfolio_info.objects.first()
    }

    return render(request, "index.html", context)


def portfolio_detail(request, pk):

    article = get_object_or_404(
        Portfolio,
        id=pk
    )

    return render(request, "portfolio-details.html", {
    "article": article
    })