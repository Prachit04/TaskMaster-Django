# 🚀 TaskMaster – Django To-Do List Application

TaskMaster is a full-stack task management web application developed using **Python and Django**. It allows users to organize daily activities, manage tasks, set priorities, track deadlines, and monitor productivity through a simple dashboard.

The application also supports **Docker containerization**, making it easier to build and run the project in an isolated environment.

## ✨ Features

- User registration, login, and logout.
- Create, view, update, and delete tasks (CRUD).
- Set task priorities: Low, Medium, and High.
- Assign due dates to tasks.
- Mark tasks as completed or pending.
- Dashboard with task statistics.
- Search and filter tasks.
- User-specific task management.
- Docker support for containerized execution.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend framework |
| SQLite | Database |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| Bootstrap | Responsive UI |
| Docker | Containerization |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
TaskMaster/
│
├── taskmaster/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── todos/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
│
├── templates/
├── static/
│
├── Dockerfile
├── .dockerignore
├── docker-compose.yml
├── requirements.txt
├── manage.py
├── README.md
└── .gitignore
```

## ⚙️ Installation Without Docker

### 1. Clone the repository

```bash
git clone https://github.com/Prachit04/TaskMaster-Django.git
```

### 2. Navigate to the project

```bash
cd TaskMaster-Django
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open in your browser:

```text
http://127.0.0.1:8000/
```

## 🐳 Running with Docker

TaskMaster supports Docker to run the Django application inside a container.

### Prerequisites

- Docker Desktop installed.
- Docker Engine running.
- Docker Compose available.

### 1. Build the Docker image

From the project root directory:

```bash
docker build -t taskmaster .
```

### 2. Run the container

```bash
docker run -p 8000:8000 taskmaster
```

### 3. Access the application

Open:

```text
http://localhost:8000/
```

### Using Docker Compose

You can also use Docker Compose to build and start the application:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up -d --build
```

Stop the application:

```bash
docker compose down
```

### Useful Docker Commands

| Command | Description |
|---|---|
| `docker images` | List available images |
| `docker ps` | Show running containers |
| `docker ps -a` | Show all containers |
| `docker build -t taskmaster .` | Build application image |
| `docker run -p 8000:8000 taskmaster` | Run container |
| `docker logs CONTAINER_ID` | View container logs |
| `docker stop CONTAINER_ID` | Stop a container |
| `docker compose up --build` | Build and run using Compose |
| `docker compose down` | Stop Compose services |

## 🗄️ Database

TaskMaster uses SQLite as its default database.

The Task model includes:

- User – Task owner.
- Title – Task name.
- Description – Task details.
- Due Date – Task deadline.
- Priority – Low, Medium, or High.
- Completed – Task completion status.
- Created At – Task creation timestamp.

## 🔮 Future Enhancements

- Task categories and labels.
- Email reminders and notifications.
- Calendar integration.
- REST API using Django REST Framework.
- Dark mode.
- Drag-and-drop task management.
- Production deployment using cloud hosting.
- PostgreSQL database support.

## 🎯 Learning Outcomes

Through this project, I explored:

- Django MVT architecture.
- Database design and Django ORM.
- CRUD operations.
- User authentication and authorization.
- Django forms and URL routing.
- Frontend and backend integration.
- Docker image creation and containerization.
- Git and GitHub version control.

## 👨‍💻 Author

**Prachit Karde**

GitHub: [@Prachit04](https://github.com/Prachit04)

Project Repository: [TaskMaster-Django](https://github.com/Prachit04/TaskMaster-Django)

## 📜 License

This project is open-source and available under the MIT License.

---

⭐ If you find this project useful, consider giving it a star!