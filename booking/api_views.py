from rest_framework import generics

from .models import Specialist
from .serializers import SpecialistSerializer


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
