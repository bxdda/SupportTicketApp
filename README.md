<p align="center">
  <img src="admin.jpg" alt="Django Admin View" height="400" width="800"/> 
</p>

# Support Ticket App 

## Overview

Small internal support ticket application using Django and PostgreSQL.

The application allows admins to:

* Create and manage support tickets
* Read/Write ticket status and priority
* Assign tickets to users
* Search and filter tickets 

---

## Features

* Ticket model with:

  * Title
  * Description
  * Status (New, In Progress, Resolved)
  * Priority (Low, Medium, High)
  * Requester name and email
  * Assigned user
  * Created timestamp
  * Update timestamp

* Django Admin Customization:

    List Display:
    * Title
    * Description
    * Status (New, In Progress, Resolved)
    * Priority (Low, Medium, High)
    * Requester name and email
    * Assigned user
    * Created timestamp

  * Searching title, requester_name, and requester_email fields
  * Filters for status and priority
  * Ordering by priority (High → Low), then by creation timestamp (Oldest → Newest)

---

## Tech Stack

* Python
* Django
* PostgreSQL

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/bxdda/SupportTicketApp
cd SupportTicketApp
```

---

### 2. Create and activate virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure PostgreSQL
[Install PostgreSQL (if it is not already installed).](https://www.enterprisedb.com/downloads/postgres-postgresql-downloads)

Make sure PostgreSQL is installed and running.

Run psql:
```bash
psql -U postgres
```

Create a database:

```sql
CREATE DATABASE ticket_db;
```
Quit psql:
```sql
\q
```

---

### 5. Update database settings

In `config/settings.py`, update the `DATABASES` section with your credentials:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ticket_db',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

### 6. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 7. Create superuser

```bash
python manage.py createsuperuser
```

---

### 8. Run the server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/admin/
```

---

## Sample Data

At least 8 sample tickets have been created through the Django admin interface to demonstrate:

* Filtering
* Searching
* Ordering behavior

---

## Notes

* Priority is implemented using `IntegerChoices` to ensure correct ordering (High → Low).
* The `assigned_to` field uses Django’s built-in `User` model.
* Timestamps are automatically managed using `auto_now_add` and `auto_now`.
* Bulk Resolved is implemented using Admin actions