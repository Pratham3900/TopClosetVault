# TopClosetVault

GitHub: https://github.com/Pratham3900/TopClosetVault

A Django platform to buy, sell and consign authenticated luxury fashion.

## Tech Stack
- Python 3.12+, Django
- SQLite
- HTML, CSS

## Apps
| App | Purpose |
|---|---|
| `core` | Home page and common pages |
| `accounts` | Users (custom user model) |
| `catalog` | Products |
| `orders` | Cart, orders and shipping |
| `consignments` | Consignments, authenticity and valuation |

## Week 1: Project Initialization and Django Setup

### Step 1: Project and application structure
- Created the Django project with 5 focused apps
- Added `templates/`, `static/` and `media/` folders

### Step 2: Database and development environment
- Created a Python virtual environment (`venv`)
- Added a `.env` file for `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` (not committed to Git)
- Configured SQLite and ran migrations
- Added `requirements.txt` and `.gitignore`

### Step 3: Testing and GitHub
- Added tests for the home page and app registration
- Pushed the code to GitHub

## Setup (Windows PowerShell)

1. Clone the repository
```powershell
git clone https://github.com/Pratham3900/TopClosetVault.git
cd TopClosetVault
```

2. Create and activate a virtual environment
```powershell
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```powershell
pip install -r requirements.txt
```

4. Create a `.env` file next to `manage.py`
```
SECRET_KEY='your-secret-key'
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

Generate a secret key with:
```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

5. Set up the database and admin account
```powershell
python manage.py migrate
python manage.py createsuperuser
```

6. Run the server
```powershell
python manage.py runserver
```

- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Tests
```powershell
python manage.py test
```

## Branches
- `main`: stable code
- `develop`: reviewed work
- `feature/week1-setup`
