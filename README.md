# Django Multi-Feature Website — Modernized Course Portfolio Project

> A modernized university Django course project demonstrating authenticated CRUD, a CAPTCHA guestbook, relational models, image uploads, cookies/sessions, and SQLite.

這個 repository 將 2023 年的大學 Django 課程練習整理成可重現、具測試、無原始個資的作品集版本。重點是展示 Django 基礎與舊專案整理能力，而不是模擬商業級 SaaS。

## Screenshots

| Home | News |
|---|---|
| ![Home](screenshots/home.png) | ![News](screenshots/news.png) |

| Guestbook | Flowers |
|---|---|
| ![Guestbook](screenshots/board.png) | ![Flowers](screenshots/flowers.png) |

## Features

- Public news list and detail pages with atomic view-count updates.
- Staff-only news Create, Update, and Delete operations.
- Public guestbook with `ModelForm`, pagination, CSRF, and CAPTCHA validation.
- Flower CRUD with Category (`ForeignKey`), Tag (`ManyToManyField`), Unicode slug, and image upload.
- Django built-in login, logout, password validation, and safe registration.
- Cookie page-count and Session vote learning lab.
- Student `ModelForm` CRUD lab using synthetic data only.
- SQLite, reproducible migrations, synthetic fixture, and automated tests.

## Tech stack

- Python 3.12 recommended; Python 3.10+ supported by Django 5.2.
- Django 5.2 LTS
- django-simple-captcha
- Pillow
- SQLite
- Server-rendered Django templates and local CSS

## Local setup

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures\demo_data.json
python manage.py createsuperuser
python manage.py runserver
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures/demo_data.json
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The synthetic fixture intentionally contains no user account; create a local superuser to access `/news/manage/`.

## Configuration

Development works with safe local defaults. Copy `.env.example` values into your own environment before deployment; this project deliberately does not include a `.env` loader or any real secret.

Required production decisions include a unique `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, an explicit host list, HTTPS redirect, secure cookies, HSTS, a production database, static/media hosting, and a real WSGI/ASGI server.

## Tests and checks

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
python manage.py collectstatic --noinput
```

Tests cover public smoke routes, authentication boundaries, staff-only news management, POST-only delete operations, CAPTCHA validation, image upload, Cookie/Session behavior, missing objects, and fixture loading.

## Data and privacy policy

- `db.sqlite3`, historical JSON exports, sessions, password hashes, original uploads, and the private source snapshot are excluded by `.gitignore`.
- `fixtures/demo_data.json` contains only synthetic News, Board, Flower, Category, and Tag records.
- No demo password or default staff account is committed.
- Student records are not included in the fixture.

## Project structure

```text
firstproj/            Project settings and root URL composition
news/                 Public news and staff-only management
boardapp/             CAPTCHA guestbook
flower/               Relational model and image upload CRUD
CookieSessionApp/     Built-in auth integration and safe labs
students/             ModelForm CRUD learning lab
myapp/                Portfolio home and template basics lab
fixtures/             Synthetic demo data
templates/            Namespaced server-rendered templates
static/               Local portfolio CSS
tests/                Cross-app fixture tests
docs/                 Architecture, routes, evolution, interview guide
```

See [architecture](docs/architecture.md), [route map](docs/routes.md), and [project evolution](docs/project_evolution.md) for implementation details.

## Portfolio description

> 以 Django 課程專案練習 Web 後端基礎，實作新聞與花卉資料 CRUD、CAPTCHA 留言板、登入登出，以及 Cookie／Session 範例；使用 Django URL routing、function-based views、templates、forms、models 與 ORM 串接頁面和 SQLite 資料儲存。後續將原始課程程式整理為可重現、具測試與不含個資的作品集版本。

## Known limits

- SQLite and Django's development server are for local demonstration.
- Uploaded media is local-only; cloud/object storage is not configured.
- There is no REST API, frontend framework, Docker, CI/CD, or production deployment.
- Staff permissions are intentionally simple: the Django `is_staff` flag controls news management.

## License

MIT. The synthetic text and new local CSS belong to this portfolio edition. Historical course assets and data are not part of the public project.
