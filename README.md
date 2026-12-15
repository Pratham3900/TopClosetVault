# TopClosetVault

Luxury designer-closet platform. This is the Week 1 scaffold: Django project, PostgreSQL models, a health API and a Tailwind luxury base template.

## Tech stack

- Python 3.10+, Django 5.2
- PostgreSQL
- Tailwind CSS 3 (built with Node.js)

## Project structure

```
TopClosetVault/
├── config/                  Django project settings and URLs
├── core/                    Home page and health API
├── accounts/                Custom user model (table: users)
├── catalog/                 Designers and items (tables: web_designers, web_items)
├── orders/                  Orders and inspections (tables: web_orders, web_inspections)
└── web/
    ├── public-website/      Public pages (home.html)
    ├── user-panel/          Customer panel
    ├── staff-panel/         Staff panel 
    ├── web-admin/           Admin panel 
    └── shared-ui/           Base template, header, footer, Tailwind source and static files
```

## Brand colors

| Name       | Hex       |
|------------|-----------|
| Dark Green | `#0E4D47` |
| Gold       | `#8C6A1F` |
| Rust       | `#B4552B` |

## Setup

### 1. Clone and create the virtual environment

```powershell
git clone https://github.com/Pratham3900/TopClosetVault/
cd TopClosetVault
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate with `source venv/bin/activate`.

### 2. Create the PostgreSQL database

Run `psql -U postgres`, then:

```sql
CREATE USER tcv_user WITH PASSWORD 'tcv_pass123' CREATEDB;
CREATE DATABASE topclosetvault OWNER tcv_user;
```

### 3. Add the `.env` file

Create `.env` in the project root:

```
SECRET_KEY=change-this-to-a-long-random-string
DEBUG=True
DB_NAME=topclosetvault
DB_USER=tcv_user
DB_PASSWORD=tcv_pass123
DB_HOST=localhost
DB_PORT=5432
```

### 4. Build the CSS

```powershell
npm install
npm run build
```

While editing templates, run `npm run watch` in a second terminal if the script is set up in your `package.json`.

### 5. Migrate and run

```powershell
python manage.py migrate
python manage.py runserver
```

Open http://localhost:8000.

## API

| Method | URL           | Response             |
|--------|---------------|----------------------|
| GET    | `/api/health` | `{"status": "ok"}`   |

## Database tables

| Table             | Description                          | Links to                       |
|-------------------|--------------------------------------|--------------------------------|
| `users`           | Customers, staff and admins          | none                           |
| `web_designers`   | Designer brands                      | none                           |
| `web_items`       | Items for sale                       | `web_designers`                |
| `web_orders`      | Customer orders                      | `users`, `web_items`           |
| `web_inspections` | Inspection result for an order       | `web_orders`, `users` (inspector) |

Check them with:

```powershell
psql -U tcv_user -d topclosetvault -c "\dt"
```

## Tests

```powershell
python manage.py test
```

## Git workflow

- Work on a feature branch, for example `web/core-setup`
- Commit messages follow `feat: ...`, `fix: ...`
- Open pull requests into `develop`

## Week 1 status

- [x] Project folders and Django project
- [x] Tailwind luxury base template, header and footer
- [x] PostgreSQL models and migrations (5 tables)
- [x] `GET /api/health`
