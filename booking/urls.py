from django.urls import path

from . import views

app_name = "booking"

urlpatterns = [
    path("", views.specialist_list, name="specialist_list"),
    path("specialists/<int:pk>/", views.specialist_detail, name="specialist_detail"),
    path(
        "appointments/<int:pk>/book/",
        views.book_appointment,
        name="book_appointment",
    ),
]
