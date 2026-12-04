> ℹ️ To gałąź `lab-06` repozytorium kursowego: stan projektu po labie 6.
> Opis repozytorium i listę gałęzi znajdziesz na [gałęzi `main`](https://github.com/kropiak/swps-aplikacje-www-labs).

# Konsultacje psychologiczne: rezerwacja wizyt

Aplikacja do rezerwacji konsultacji psychologicznych, tworzona na zajęciach
„Projektowanie aplikacji webowych” (SWPS).

## Uruchomienie

    python -m venv .venv
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed
    python manage.py runserver

## Planowane funkcje

- przeglądanie listy specjalistów
- rezerwacja wizyty
- opinie po wizycie
- przypomnienia e-mail o wizycie
- panel administratora

## Technologie

- [Python](https://www.python.org/): język programowania
- [Django](https://www.djangoproject.com/): framework webowy (**od labu 3**)
- [Django REST Framework](https://www.django-rest-framework.org/) i [drf-spectacular](https://drf-spectacular.readthedocs.io/): REST API i dokumentacja OpenAPI / Swagger UI (**od labu 6**)
- [git](https://git-scm.com/) i [GitHub](https://github.com/): kontrola wersji
