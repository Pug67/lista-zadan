# Lista zadań - REST API

Proste REST API do zarządzania listą zadań, napisane w Pythonie z użyciem FastAPI.
To mój pierwszy projekt backendowy.

## Funkcje

- dodawanie zadań (POST)
- pobieranie listy zadań i pojedynczego zadania (GET)
- edycja zadania (PUT)
- usuwanie zadania (DELETE)
- automatyczna dokumentacja API w przeglądarce

## Technologie

- Python 3.12
- FastAPI
- Pydantic

## Jak uruchomić

1. Pobierz projekt:

```
git clone https://github.com/Pug67/lista-zadan.git
cd lista-zadan
```

2. Utwórz i aktywuj środowisko wirtualne (Windows):

```
python -m venv venv
venv\Scripts\activate
```

3. Zainstaluj biblioteki:

```
pip install "fastapi[standard]"
```

4. Uruchom serwer:

```
fastapi dev main.py
```

5. Otwórz dokumentację w przeglądarce: http://127.0.0.1:8000/docs

## Endpointy

| Metoda | Adres | Opis |
|--------|-------|------|
| GET | /tasks | lista wszystkich zadań |
| GET | /tasks/{id} | jedno zadanie |
| POST | /tasks | dodanie zadania |
| PUT | /tasks/{id} | zmiana zadania |
| DELETE | /tasks/{id} | usunięcie zadania |

## Plany na przyszłość

- zapis danych w bazie SQL (obecnie dane są w pamięci i znikają po restarcie)
- logowanie użytkowników
- testy automatyczne
- uruchamianie w Dockerze