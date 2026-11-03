from django import forms

from .models import Appointment, Review

INPUT_CLASSES = (
    "w-full rounded-lg border border-slate-300 px-3 py-2 text-sm "
    "focus:border-indigo-600 focus:outline-none"
)


class BookingForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["patient_name", "patient_email", "notes"]
        labels = {
            "patient_name": "Imię i nazwisko pacjenta",
            "patient_email": "Adres e-mail",
            "notes": "Dodatkowe informacje (opcjonalnie)",
        }
        widgets = {
            "patient_name": forms.TextInput(attrs={"class": INPUT_CLASSES}),
            "patient_email": forms.EmailInput(attrs={"class": INPUT_CLASSES}),
            "notes": forms.Textarea(attrs={"class": INPUT_CLASSES, "rows": 3}),
        }

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.fields["patient_name"].required = True
        self.fields["patient_email"].required = True


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["author_name", "rating", "comment"]
        labels = {
            "author_name": "Twoje imię lub podpis",
            "rating": "Ocena (1–5)",
            "comment": "Komentarz (opcjonalnie)",
        }
        widgets = {
            "author_name": forms.TextInput(attrs={"class": INPUT_CLASSES}),
            "rating": forms.NumberInput(
                attrs={"class": INPUT_CLASSES, "min": 1, "max": 5}
            ),
            "comment": forms.Textarea(attrs={"class": INPUT_CLASSES, "rows": 3}),
        }

    def clean_rating(self) -> int:
        rating = self.cleaned_data["rating"]
        if not 1 <= rating <= 5:
            raise forms.ValidationError("Ocena musi być liczbą od 1 do 5.")
        return rating
