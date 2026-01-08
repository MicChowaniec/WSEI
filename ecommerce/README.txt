MINI PLATFORM E-COMMERCE – FASTAPI

1. OPIS PROJEKTU

Projekt przedstawia uproszczoną platformę e-commerce zaimplementowaną
w języku Python z wykorzystaniem frameworka FastAPI.
Aplikacja została wykonana jako projekt zaliczeniowy i demonstracyjny,
z naciskiem na poprawną architekturę backendu, prosty frontend,
kontrolę dostępu użytkowników oraz testowalność aplikacji.

System umożliwia zarządzanie użytkownikami, produktami,
koszykiem zakupowym oraz panelem administratora.


2. ZAKRES FUNKCJONALNY

2.1 Użytkownicy
- rejestracja użytkownika
- logowanie i wylogowanie
- uwierzytelnianie oparte o sesje HTTP (cookies)
- rozróżnienie ról użytkowników:
  * user – zwykły użytkownik
  * admin – administrator systemu

2.2 Produkty
- wyświetlanie listy produktów
- możliwość zakupu produktów po zalogowaniu
- zarządzanie produktami przez administratora:
  * dodawanie produktów
  * usuwanie produktów

2.3 Koszyk
- koszyk przypisany do sesji użytkownika
- dostęp tylko dla zalogowanych użytkowników
- wyświetlanie zawartości koszyka

2.4 Administrator
- osobny panel administratora (/admin)
- dostęp wyłącznie dla użytkownika z rolą admin
- zarządzanie asortymentem sklepu

2.5 Testy
- testy jednostkowe backendu
- testy logowania, rejestracji, koszyka i panelu administratora
- testy przygotowane z użyciem pytest oraz FastAPI TestClient


3. ARCHITEKTURA APLIKACJI

Aplikacja została zaprojektowana w architekturze warstwowej:

- warstwa routingu (api) – endpointy HTTP
- warstwa autoryzacji (auth) – logowanie, role, sesje
- warstwa logiki biznesowej (services)
- warstwa modeli danych (models)
- warstwa prezentacji (templates, static)
- warstwa testów (tests)

Struktura projektu umożliwia łatwą rozbudowę
oraz separację odpowiedzialności poszczególnych modułów.


4. STRUKTURA KATALOGÓW

app/
- main.py
- api/
  - routes.py
  - admin.py
- auth/
  - routes.py
  - service.py
  - dependencies.py
- services/
  - store.py
- models/
  - product.py
- templates/
  - base.html
  - products.html
  - cart.html
  - login.html
  - register.html
  - admin.html
- static/
  - style.css
tests/
- conftest.py
- test_auth.py
- test_cart.py
- test_admin.py


5. ZASTOSOWANE TECHNOLOGIE

- Python 3.13
- FastAPI
- Jinja2 (frontend)
- Passlib (PBKDF2 SHA-256 – haszowanie haseł)
- Pytest
- HTTPX (klient testowy)
- HTML, CSS, JavaScript (Fetch API)


6. BEZPIECZEŃSTWO

- hasła użytkowników są przechowywane w postaci haszy
- zastosowano algorytm PBKDF2 SHA-256
- dane sesyjne przechowywane są w cookies
- dostęp do zasobów jest ograniczony na podstawie ról użytkowników
- brak przechowywania haseł w postaci jawnej


7. DANE DOMYŚLNE ADMINISTRATORA

Login: admin
Hasło: admin


8. INSTALACJA I URUCHOMIENIE

8.1 Wymagania
- Python 3.10 lub nowszy
- pip
- system Windows / Linux / macOS

--------------------------------
WINDOWS
--------------------------------

1. Utworzenie środowiska wirtualnego:
python -m venv .venv

2. Aktywacja środowiska:
.venv\Scripts\activate

3. Instalacja zależności:
pip install -r requirements.txt

4. Uruchomienie aplikacji:
python -m uvicorn app.main:app --reload

--------------------------------
LINUX / MACOS
--------------------------------

1. Utworzenie środowiska wirtualnego:
python3 -m venv .venv

2. Aktywacja środowiska:
source .venv/bin/activate

3. Instalacja zależności:
pip install -r requirements.txt

4. Uruchomienie aplikacji:
python -m uvicorn app.main:app --reload


Aplikacja dostępna będzie pod adresem:
http://127.0.0.1:8000


9. TESTY

Uruchomienie testów:

python -m pytest

Zakres testów:
- logowanie i rejestracja
- ochrona endpointów
- koszyk zakupowy
- panel administratora

Wszystkie testy przechodzą poprawnie.


10. MOŻLIWE ROZSZERZENIA

- dodanie bazy danych (SQLite/PostgreSQL)
- finalizacja zamówień
- eksport zamówień do XML
- rozbudowa frontendu
- raport pokrycia testów (coverage)


11. AUTOR
Michał Chowaniec
Projekt wykonany w celach edukacyjnych / zaliczeniowych.
