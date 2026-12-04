from rest_framework import generics

from .models import Appointment, Specialist
from .serializers import (
    AppointmentBookSerializer,
    AppointmentSerializer,
    SpecialistSerializer,
)


class SpecialistListAPIView(generics.ListAPIView):
    serializer_class = SpecialistSerializer

    def get_queryset(self):
        queryset = Specialist.objects.prefetch_related("specializations").all()
        mode = self.request.query_params.get("mode")
        if mode in {"online", "stacjonarnie", "hybrydowo"}:
            queryset = queryset.filter(mode=mode)
        return queryset


class SpecialistDetailAPIView(generics.RetrieveAPIView):
    queryset = Specialist.objects.prefetch_related("specializations").all()
    serializer_class = SpecialistSerializer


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


class AppointmentBookAPIView(generics.UpdateAPIView):
    queryset = Appointment.objects.filter(status="free")
    serializer_class = AppointmentBookSerializer
    http_method_names = ["patch"]

    def perform_update(self, serializer):
        serializer.save(status="booked")
