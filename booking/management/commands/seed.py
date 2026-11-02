"""Komenda ładująca przykładowe dane do bazy: python manage.py seed."""

from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from booking.models import Appointment, Review, Specialist, Specialization


class Command(BaseCommand):
    help = "Ładuje przykładowych specjalistów, specjalizacje, terminy i opinie."

    def handle(self, *args, **options) -> None:
        cbt, _ = Specialization.objects.get_or_create(
            name="Terapia poznawczo-behawioralna"
        )
        dzieci, _ = Specialization.objects.get_or_create(
            name="Psychologia dziecięca"
        )
        pary, _ = Specialization.objects.get_or_create(
            name="Terapia par"
        )
        psychodyn, _ = Specialization.objects.get_or_create(
            name="Psychoterapia psychodynamiczna"
        )

        spec_data = [
            {
                "first_name": "Anna",
                "last_name": "Nowak",
                "bio": "Psychoterapeutka CBT z 8-letnim doświadczeniem. Pracuje z osobami dorosłymi doświadczającymi lęku i stresu.",
                "mode": "online",
                "price": 200,
                "specs": [cbt, pary],
            },
            {
                "first_name": "Piotr",
                "last_name": "Wiśniewski",
                "bio": "Psycholog dziecięcy i młodzieżowy. Wspiera rodziców oraz dzieci w trudnościach szkolnych i emocjonalnych.",
                "mode": "stacjonarnie",
                "price": 180,
                "specs": [dzieci],
            },
            {
                "first_name": "Maria",
                "last_name": "Zielińska",
                "bio": "Specjalistka terapii par i rodzin. Pomaga w odbudowie komunikacji i przechodzeniu przez kryzysy w relacji.",
                "mode": "hybrydowo",
                "price": 220,
                "specs": [pary, cbt],
            },
            {
                "first_name": "Ewa",
                "last_name": "Lis",
                "bio": "Psychoterapeutka pracująca w nurcie psychodynamicznym. Prowadzi terapię indywidualną długoterminową.",
                "mode": "stacjonarnie",
                "price": 210,
                "specs": [psychodyn],
            },
        ]

        specialists: list[Specialist] = []
        for item in spec_data:
            specialist, _ = Specialist.objects.update_or_create(
                first_name=item["first_name"],
                last_name=item["last_name"],
                defaults={
                    "bio": item["bio"],
                    "mode": item["mode"],
                    "price": item["price"],
                },
            )
            specialist.specializations.set(item["specs"])
            specialists.append(specialist)

        # Czyścimy wcześniejsze terminy i opinie, aby seed był powtarzalny
        Appointment.objects.all().delete()
        Review.objects.all().delete()

        base_time = timezone.now().replace(
            hour=10, minute=0, second=0, microsecond=0
        ) + timedelta(days=1)

        for idx, specialist in enumerate(specialists):
            Appointment.objects.create(
                specialist=specialist,
                starts_at=base_time + timedelta(days=idx, hours=0),
                status="free",
            )
            Appointment.objects.create(
                specialist=specialist,
                starts_at=base_time + timedelta(days=idx, hours=2),
                status="free",
            )
            Appointment.objects.create(
                specialist=specialist,
                starts_at=base_time + timedelta(days=idx + 1, hours=4),
                status="booked",
                patient_name="Jan Kowalski",
                patient_email="jan.kowalski@example.com",
                notes="Pierwsza konsultacja",
            )

        reviews_data = [
            (specialists[0], "Marta K.", 5, "Bardzo empatyczna atmosfera i konkretne wskazówki już po pierwszym spotkaniu."),
            (specialists[0], "Tomasz W.", 5, "Wygodna forma online, pełen profesjonalizm."),
            (specialists[1], "Karolina P.", 5, "Świetne podejście do dziecka, syn chętnie przychodzi na spotkania."),
            (specialists[2], "Michał i Agnieszka", 4, "Spotkania pomogły nam spokojniej rozmawiać o trudnych tematach."),
            (specialists[3], "Aleksandra N.", 5, "Uważna i zaangażowana terapeutka, polecam."),
        ]
        for specialist, author, rating, comment in reviews_data:
            Review.objects.create(
                specialist=specialist,
                author_name=author,
                rating=rating,
                comment=comment,
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Gotowe! Załadowano: {Specialization.objects.count()} specjalizacje, "
                f"{Specialist.objects.count()} specjalistów, "
                f"{Appointment.objects.count()} terminów i "
                f"{Review.objects.count()} opinii."
            )
        )
