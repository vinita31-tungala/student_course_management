# Student Course Management API

A RESTful API built using **FastAPI** and **Python** to manage students, courses, and student course enrollments. The project follows a modular architecture by separating routing, business logic, database models, and schemas to make the application organized, reusable, and maintainable.

## Technologies Used

- **Python** – Backend programming
- **FastAPI** – REST API development
- **SQLAlchemy** – Database ORM
- **MySQL** – Database management (if configured)
- **Pydantic** – Data validation and serialization
- **Uvicorn** – ASGI server
- **Swagger UI** – API documentation and testing

## Project Structure

```text
student_course_management/
│
├── routers/
│   ├── students.py
│   ├── courses.py
│   └── enrollments.py
│
├── schemas/
│   ├── students.py
│   ├── courses.py
│   ├── enrolls.py
│   └── joins.py
│
├── services/
│   ├── students.py
│   ├── courses.py
│   └── enrollments.py
│
├── database.py
├── models.py
├── main.py
├── .gitignore
└── README.md
```

## Project Architecture

The application follows a modular structure:

- **Routers:** Handle API endpoints and HTTP requests for students, courses, and enrollments.
- **Services:** Contain the business logic and database operations, keeping the router files clean.
- **Schemas:** Define request and response structures and validate incoming data.
- **Models:** Define the database tables using SQLAlchemy.
- **Database:** Handles the database connection and session management.
- **Main:** Creates the FastAPI application and registers the routers using `include_router()`.

## Main Modules

### 1. Student Management
Handles student-related operations, including managing student records.

### 2. Course Management
Handles course-related operations and course information.

### 3. Enrollment Management
Manages student enrollments in courses and related information.

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/vinita31-tungala/student_course_management.git
```

### Step 2: Navigate to the project directory

```bash
cd student_course_management
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Otherwise, install the required packages based on your project configuration.

### Step 6: Configure the database

Update the database connection settings in `database.py` to match your local database configuration.

### Step 7: Run the application

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the application, access the automatically generated API documentation:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can explore and test the available API endpoints through Swagger UI.

## Key Highlights

- Developed REST APIs using FastAPI.
- Organized the application using routers, services, and schemas.
- Separated business logic from API endpoint definitions.
- Used SQLAlchemy for database interaction.
- Implemented structured request and response validation.
- Integrated multiple modules for student, course, and enrollment management.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building RESTful APIs using FastAPI.
- Implementing modular and maintainable backend architecture.
- Working with SQLAlchemy and database sessions.
- Understanding API routing and service-layer separation.
- Validating API requests and responses using Pydantic.
- Testing APIs using Swagger UI.

