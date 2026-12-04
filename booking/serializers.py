from rest_framework import serializers

from .models import Specialist, Specialization


class SpecializationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialization
        fields = ["id", "name"]


class SpecialistSerializer(serializers.ModelSerializer):
    mode_display = serializers.CharField(source="get_mode_display", read_only=True)
    specializations = SpecializationSerializer(many=True, read_only=True)

    class Meta:
        model = Specialist
        fields = [
            "id",
            "first_name",
            "last_name",
            "bio",
            "mode",
            "mode_display",
            "price",
            "specializations",
        ]
