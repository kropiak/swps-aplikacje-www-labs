from django.contrib import admin

from .models import Appointment, Review, Specialist, Specialization


class AppointmentInline(admin.TabularInline):
    model = Appointment
    extra = 1


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0


@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Specialist)
class SpecialistAdmin(admin.ModelAdmin):
    list_display = ["first_name", "last_name", "mode", "price"]
    list_filter = ["mode", "specializations"]
    search_fields = ["first_name", "last_name", "bio"]
    filter_horizontal = ["specializations"]
    inlines = [AppointmentInline, ReviewInline]


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ["specialist", "starts_at", "status", "patient_name"]
    list_filter = ["status", "specialist"]
    search_fields = ["patient_name", "patient_email", "specialist__last_name"]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["specialist", "author_name", "rating", "created_at"]
    list_filter = ["rating", "specialist"]
    search_fields = ["author_name", "comment"]
