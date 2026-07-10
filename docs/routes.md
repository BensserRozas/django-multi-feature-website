# Route map

| Method | Route | Name | Access | Purpose |
|---|---|---|---|---|
| GET | `/` | `home` | Public | Portfolio landing page |
| GET | `/news/` | `news:index` | Public | Published news |
| GET | `/news/<id>/` | `news:detail` | Public | Published news detail |
| GET | `/news/manage/` | `news:manage` | Staff | All news records |
| GET/POST | `/news/manage/new/` | `news:create` | Staff | Create news |
| GET/POST | `/news/manage/<id>/edit/` | `news:edit` | Staff | Edit news |
| POST | `/news/manage/<id>/delete/` | `news:delete` | Staff | Delete news |
| GET | `/board/` | `board:list` | Public | Guestbook list |
| GET/POST | `/board/new/` | `board:create` | Public | CAPTCHA guestbook form |
| GET | `/flowers/` | `flowers:list` | Public | Flower list |
| GET | `/flowers/<slug>/` | `flowers:detail` | Public | Flower detail |
| GET/POST | `/flowers/new/` | `flowers:create` | Authenticated | Create flower |
| GET/POST | `/flowers/<id>/edit/` | `flowers:edit` | Authenticated | Edit flower |
| POST | `/flowers/<id>/delete/` | `flowers:delete` | Authenticated | Delete flower |
| GET/POST | `/accounts/login/` | `accounts:login` | Public | Django login |
| POST | `/accounts/logout/` | `accounts:logout` | Authenticated | Django logout |
| GET/POST | `/accounts/register/` | `accounts:register` | Public | Safe registration |
| GET | `/accounts/profile/` | `accounts:profile` | Authenticated | Account summary |
| GET | `/labs/cookie-session/` | `labs:cookie-session` | Public | Safe Cookie/Session demonstration |
| POST | `/labs/cookie-session/vote/` | `labs:vote` | Public | Session-scoped vote |
| GET | `/labs/students/` | `students:list` | Public | Synthetic Student records |
| GET/POST | `/labs/students/new/` | `students:create` | Authenticated | Create Student record |
| GET/POST | `/labs/students/<id>/edit/` | `students:edit` | Authenticated | Edit Student record |
| POST | `/labs/students/<id>/delete/` | `students:delete` | Authenticated | Delete Student record |
| GET | `/labs/basics/` | `basics-lab` | Public | Basic template exercise |
| GET | `/admin/` | Django admin | Staff | Framework admin |

All application links use `url` tags and route names; templates do not depend on hard-coded legacy paths.
