from rest_framework import serializers

from .models import Appointment, Specialist, Specialization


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


class AppointmentSerializer(serializers.ModelSerializer):
    specialist_name = serializers.StringRelatedField(source="specialist", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "specialist",
            "specialist_name",
            "starts_at",
            "status",
            "status_display",
            "patient_name",
            "notes",
        ]


class AppointmentBookSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(max_length=100, required=True, allow_blank=False)
    patient_email = serializers.EmailField(required=True, allow_blank=False)
    notes = serializers.CharField(required=False, allow_blank=True, default="")

    class Meta:
        model = Appointment
        fields = [
            "id",
            "specialist",
            "starts_at",
            "status",
            "patient_name",
            "patient_email",
            "notes",
        ]
        read_only_fields = ["id", "specialist", "starts_at", "status"]

    def validate(self, attrs):
        if not attrs.get("patient_name"):
            raise serializers.ValidationError(
                {"patient_name": "Podaj imię i nazwisko pacjenta."}
            )
        if not attrs.get("patient_email"):
            raise serializers.ValidationError(
                {"patient_email": "Podaj adres e-mail pacjenta."}
            )
        return attrs
