# Project evolution

## Original state

The source was a collection of university exercises created across Django 3.2, 4.1, and 4.2. It mixed two independent Django projects, centralized every route, kept duplicate Python/HTML files, used multiple authentication flows, and depended on local SQLite data. Several CRUD operations were incomplete or unsafe.

The historical source is preserved locally for audit purposes but is excluded from version control.

## Portfolio edition decisions

1. Curate rather than rewrite: retain the original domain apps and function-based views.
2. Make the project reproducible: pin Django 5.2 dependencies and replay migrations from an empty database.
3. Treat original data as private: replace databases and malformed exports with synthetic fixtures.
4. Consolidate authentication: remove unused allauth/socialaccount and use Django's built-in forms.
5. Restore HTTP semantics: reads use GET; writes and deletes use POST with CSRF.
6. Make authorization visible: staff manages news; authenticated users manage flowers and Student lab records.
7. Fix demonstrable defects: pagination globals, missing templates, file uploads, duplicate CAPTCHA URLs, relative media paths, and unsafe Cookie/Session enumeration.
8. Add tests and documentation before adding infrastructure.

## Intentionally not added

- REST API or frontend framework
- PostgreSQL migration
- Docker or cloud deployment
- CI/CD pipeline
- service/repository architecture
- social login providers

Those additions would increase surface area without improving the current goal: demonstrating Django fundamentals and the ability to responsibly modernize legacy coursework.
