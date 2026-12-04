from django.urls import path

from . import api_views

urlpatterns = [
    path(
        "specialists/",
        api_views.SpecialistListAPIView.as_view(),
        name="api_specialist_list",
    ),
    path(
        "specialists/<int:pk>/",
        api_views.SpecialistDetailAPIView.as_view(),
        name="api_specialist_detail",
    ),
    path(
        "appointments/",
        api_views.AppointmentListAPIView.as_view(),
        name="api_appointment_list",
    ),
    path(
        "appointments/<int:pk>/book/",
        api_views.AppointmentBookAPIView.as_view(),
        name="api_appointment_book",
    ),
]
