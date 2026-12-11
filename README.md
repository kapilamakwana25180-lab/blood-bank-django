# Blood Bank Management System (Django)

Features: user sign up / login, donor registration, donor search (blood group + city),
live blood stock, blood requests, admin approval that deducts stock.

## Run it
```bash
python -m venv venv
venv\Scripts\activate          # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ to manage
stock, donors and requests (select requests, then choose "Approve selected requests").

## Structure
- `config/`  project settings and root URLs
- `core/models.py`  Donor, BloodStock, BloodRequest
- `core/views.py`  pages and logic
- `core/admin.py`  admin panel and approve/reject actions
- `core/templates/`  HTML pages
