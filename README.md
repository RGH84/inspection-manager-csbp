# Inspection Manager

Cyber Security Base – Course Project I

Inspection Manager is a simple web application for managing
electrical inspection observations.

The project uses the OWASP Top 10 (2021) list.

## Technologies

- Python 3.12
- Django
- SQLite
- HTML and CSS
- Fernet encryption (cryptography)

## Requirements

- Python 3.12
- pip
- Git

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RGH84/inspection-manager.git
cd inspection-manager
```

### 2. Create and activate a virtual environment

Linux and macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (Command Prompt):

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the environment

Copy `.env.example` to `.env` in the project root.

Linux and macOS:

```bash
cp .env.example .env
```

Windows (Command Prompt):

```cmd
copy .env.example .env
```

Generate an encryption key:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Add the generated key to the `.env` file:

```text
INSPECTION_ENCRYPTION_KEY=your_generated_key
```

Replace `your_generated_key` with the generated key.

The key is needed for encrypting the sample access codes and testing the encryption fix for FLAW 2.

Do not commit the `.env` file to Git.

### 5. Create the database and test data

```bash
python manage.py migrate
python manage.py seed_data
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Test users

| Username | Password |
|----------|----------|
| inspector1 | Inspector123! |
| inspector2 | Inspector456! |

Both users have sample inspection observations.

## Features

- User registration
- Login and logout
- List inspection observations
- Add new observations
- View individual observations
- Search observations by site name
- Store inspection site access codes

## Security warning

This application is intended for educational purposes only.
It contains intentional security vulnerabilities.

Run the application locally. Do not deploy it to a public
server or use real personal or confidential data.
