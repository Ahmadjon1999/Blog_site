# Blog API

A Blog API system with Token authentication, built with Django Rest Framework.

## Installation steps

### 1. Clone the repo
git clone <github_link>
cd rest_frame

### 2. Virtual environment
python -m venv .venv
.venv\Scripts\activate

### 3. Install the libraries
pip install -r requirements.txt

### 4. Create a .env file
Use the .env example below

### 5. Migrations
python manage.py migrate

### 6. Start the server
python manage.py runserver

## .env example
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

## API Endpoints

### Auth
| URL | Method | Description | Token required |
|-----|--------|--------|---------------|
| /signup/ | GET | Sign-up page | No |
| /signup/ | POST | Sign up | No |
| /signin/ | GET | Login page | No |
| /signin/ | POST | Login | No |
| /signOut/ | POST | Logout | Yes |
| /profile/ | GET | Profile information | Yes |
| /profile_update/ | GET | Update page | Yes |
| /profile_update/ | PATCH | Update profile | Yes |

### Post
| URL | Method | Description | Token required |
|-----|--------|--------|---------------|
| /post_list/ | GET | All posts | No |
| /post_list/ | POST | Create a post | Yes |
| /post_detail/<pk>/ | GET | Post detail | No |
| /post_detail/<pk>/ | PATCH | Update a post | Yes (owner) |
| /post_detail/<pk>/ | DELETE | Delete a post | Yes (owner) |
| /post_search/ | GET | Search | No |

### Comment
| URL | Method | Description | Token required |
|-----|--------|--------|---------------|
| /comments/ | GET | All comments | No |
| /comments/<pk>/ | POST | Create a comment | Yes |
| /comments/<pk>/ | GET | Comment detail | No |
| /comments/<pk>/ | PATCH | Update a comment | Yes (owner) |
| /comments/<pk>/ | DELETE | Delete a comment | Yes (owner) |

### Like
| URL | Method | Description | Token required |
|-----|--------|--------|---------------|
| /like/<pk>/ | POST | Like / remove like | Yes |

## Search
| Parameter | Example | Description |
|----------|-------|--------|
| search | /post_search/?search=fantasy | By title, content, category |
| category | /post_search/?category=fiction | By category name |
| ordering | /post_search/?ordering=create_at | Sort by date |


# DOCKER - RUNNING THE PROJECT

## 1. Installation
- [ ] Install Docker Desktop (docker.com)
- [ ] Update WSL: wsl --update --web-download

## 2. Libraries
- [ ] pip install gunicorn
- [ ] pip install psycopg2-binary
- [ ] pip freeze > requirements.txt

## 3. Create files in the project folder

### Dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

# For local:
# CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# For production:
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]


### .dockerignore
.venv/
__pycache__/
*.pyc
.env
db.sqlite3
media/*
!media/.gitkeep


### docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      POSTGRES_DB: mydb
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: mypassword
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:


### .env
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=mydb
DB_USER=postgres
DB_PASSWORD=mypassword
DB_HOST=db
DB_PORT=5432


## 4. Running
- [ ] docker-compose up --build
- [ ] docker-compose exec web python manage.py migrate

## 5. On an Ubuntu server
- [ ] sudo apt install docker.io
- [ ] sudo apt install docker-compose
- [ ] git clone <link>
- [ ] Create a .env file
- [ ] docker-compose up --build
- [ ] docker-compose exec web python manage.py migrate
