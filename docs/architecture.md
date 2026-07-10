# Architecture

## Overview

This is a server-rendered Django project using the standard MTV flow:

```mermaid
flowchart LR
  Browser --> URLs[Namespaced URL routing]
  URLs --> Views[Function-based views]
  Views --> Forms[Forms and validation]
  Views --> ORM[Django ORM]
  ORM --> SQLite[(SQLite)]
  Views --> Templates[Django templates]
  Templates --> Browser
  Uploads[Validated image uploads] --> Media[Local media directory]
```

## App responsibilities

| App | Responsibility | Write access |
|---|---|---|
| `news` | Public news and management CRUD | Active staff only |
| `boardapp` | Public CAPTCHA guestbook | Anonymous with validated CAPTCHA |
| `flower` | Relational Flower/Category/Tag demo and images | Authenticated users |
| `CookieSessionApp` | Login, logout, registration, profile, Cookie/Session lab | Registration public; profile authenticated |
| `students` | Synthetic ModelForm CRUD lab | Authenticated users |
| `myapp` | Portfolio landing page and template basics | Read-only |

## Security boundaries

- CSRF middleware is enabled and every HTML POST form includes a CSRF token.
- Delete views use `require_POST`; a GET request never deletes data.
- News management uses a staff predicate; Flower and Student writes use `login_required`.
- Registration uses Django's `UserCreationForm` and password validators.
- No route creates a predefined staff account.
- Cookie output is not reflected from arbitrary user input; the example Cookie uses HttpOnly and SameSite=Lax.
- Original databases, sessions, hashes, exports, and media are absent from the public tree.

## Data model

- `NewsUnit`: category, editor name, title, content, publication flag, updated timestamp, view count.
- `BoardUnit`: visitor display name, gender choice, title, content, private optional Email, response, timestamp.
- `Flower`: Category foreign key, Tag many-to-many relationship, Unicode slug, optional image.
- `Student`: isolated learning model using synthetic identifiers.

The original migrations remain unchanged. Portfolio-specific changes are represented by later forward migrations so an empty database can replay the full history.
