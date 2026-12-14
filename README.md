# FastAPI Student API

A beginner-friendly REST API built using **Python, FastAPI, and Pydantic**. This project demonstrates API development, request validation, and automated testing using Pytest.

## Features

- Home API endpoint
- Student details API
- Age API endpoint
- Create student using POST request
- Pydantic data validation
- Minimum age validation (18+)
- Automated API testing using Pytest
- Test coverage using pytest-cov

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- pytest-cov
- Git & GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/edigahareesh538-glitch/fastapi-project.git
cd fastapi-project
```

Install dependencies:

```bash
pip install fastapi uvicorn pytest httpx pytest-cov
```

## Run the Application

```bash
py -m uvicorn main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## Run Tests

```bash
py -m pytest -v
```

## Check Test Coverage

```bash
py -m pytest --cov=main -v
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/age` | Get age |
| GET | `/student` | Get student details |
| POST | `/create-student` | Create student |

## Validation

Student age must be 18 or above. Invalid input returns HTTP 422.

## Author

Hareesh Ediga

B.Tech – Computer Science and Engineering (AI)