from django.urls import path
from .views import index, portfolio_detail


urlpatterns = [
    path("", index, name="home"),

    path(
        "portfolio/<int:pk>/",
        portfolio_detail,
        name="portfolio_detail",
    ),
]