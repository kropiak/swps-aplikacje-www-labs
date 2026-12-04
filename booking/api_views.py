from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import generics

from .models import Appointment, Specialist
from .serializers import (
    AppointmentBookSerializer,
    AppointmentSerializer,
    SpecialistSerializer,
)


@extend_schema(
    summary="Lista specjalistów",
    parameters=[
        OpenApiParameter(
            name="mode",
            type=str,
            enum=["online", "stacjonarnie", "hybrydowo"],
            description="Opcjonalny filtr trybu pracy specjalisty.",
        ),
    ],
)
class SpecialistListAPIView(generics.ListAPIView):
    serializer_class = SpecialistSerializer

    def get_queryset(self):
        queryset = Specialist.objects.prefetch_related("specializations").all()
        mode = self.request.query_params.get("mode")
        if mode in {"online", "stacjonarnie", "hybrydowo"}:
            queryset = queryset.filter(mode=mode)
        return queryset


@extend_schema(summary="Szczegóły specjalisty")
class SpecialistDetailAPIView(generics.RetrieveAPIView):
    queryset = Specialist.objects.prefetch_related("specializations").all()
    serializer_class = SpecialistSerializer


@extend_schema(
    summary="Lista terminów wizyt",
    parameters=[
        OpenApiParameter(
            name="status",
            type=str,
            enum=["free", "booked", "cancelled"],
            description="Filtr po statusie terminu.",
        ),
        OpenApiParameter(
            name="specialist",
            type=int,
            description="Filtr po ID specjalisty.",
        ),
    ],
)
class AppointmentListAPIView(generics.ListAPIView):
    serializer_class = AppointmentSerializer

    def get_queryset(self):
        queryset = Appointment.objects.select_related("specialist").order_by("starts_at")
        status = self.request.query_params.get("status")
        if status in {"free", "booked", "cancelled"}:
            queryset = queryset.filter(status=status)

        specialist_id = self.request.query_params.get("specialist")
        if specialist_id and specialist_id.isdigit():
            queryset = queryset.filter(specialist_id=int(specialist_id))

        return queryset


@extend_schema(summary="Rezerwacja wolnego terminu")
class AppointmentBookAPIView(generics.UpdateAPIView):
    queryset = Appointment.objects.filter(status="free")
    serializer_class = AppointmentBookSerializer
    http_method_names = ["patch"]

    def perform_update(self, serializer):
        serializer.save(status="booked")
