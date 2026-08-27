# 🏥 Hospital Patient Management API

A simple **Hospital Patient Management REST API** built using **Python and FastAPI**.

This project is a practice case study focused on using **Python lists, indexing, searching, updating, and deleting elements** while understanding the basic concepts of REST APIs and FastAPI.

## 📌 Project Overview

The application manages patient information using three parallel Python lists:

* Patient names
* Patient ages
* Room numbers

The FastAPI application provides endpoints to:

* Display all patients
* Search for a specific patient
* Update a patient's room
* Update a patient's age
* Delete a patient

## 🛠️ Technologies Used

* **Python**
* **FastAPI**
* **Uvicorn**

## 📂 Data Structure

The application uses three lists:

```python
patients = ["Rahul", "Sneha", "Arjun", "Priya", "Kiran"]

ages = [25, 32, 40, 28, 35]

rooms = [101, 102, 103, 104, 105]
```

The same index represents the details of the same patient.

For example:

```text
patients[0] → Rahul
ages[0]     → 25
rooms[0]    → 101
```

Therefore, Rahul is 25 years old and assigned to room 101.

## 🔗 API Endpoints

| Method | Endpoint                        | Description           |
| ------ | ------------------------------- | --------------------- |
| GET    | `/patients`                     | Display all patients  |
| GET    | `/patients/{patient_name}`      | Search for a patient  |
| PUT    | `/patients/{patient_name}/room` | Update patient's room |
| PUT    | `/patients/{patient_name}/age`  | Update patient's age  |
| DELETE | `/patients/{patient_name}`      | Delete a patient      |

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd hospital-patient-api
```

### 3. Install dependencies

```bash
python -m pip install fastapi uvicorn
```

### 4. Start the server

```bash
python -m uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## 📖 Interactive API Documentation

FastAPI automatically provides interactive API documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

From the Swagger UI, you can test all the available endpoints directly.

## 🧪 Example Operations

### Get all patients

```text
GET /patients
```

Example response:

```json
[
    {
        "patient": "Rahul",
        "age": 25,
        "room": 101
    },
    {
        "patient": "Sneha",
        "age": 32,
        "room": 102
    }
]
```

### Search for a patient

```text
GET /patients/Rahul
```

Example response:

```json
{
    "patient": "Rahul",
    "age": 25,
    "room": 101
}
```

### Update a patient's room

```text
PUT /patients/Rahul/room?new_room=110
```

### Update a patient's age

```text
PUT /patients/Rahul/age?new_age=26
```

### Delete a patient

```text
DELETE /patients/Rahul
```

The patient's name, age, and room are removed from their respective lists.

## 🧠 Python Concepts Practiced

This project helped practice the following Python concepts:

* Lists
* List indexing
* `in` operator
* `list.index()`
* `list.pop()`
* Updating list elements
* Working with multiple related lists
* Functions
* Conditional statements
* String formatting
* Type hints

## 🌐 FastAPI Concepts Practiced

* Creating a FastAPI application
* `@app.get()`
* `@app.put()`
* `@app.delete()`
* Path parameters
* Query parameters
* Type validation
* Running an application using Uvicorn
* Testing APIs using Swagger UI

## ⚠️ Note

This project uses Python lists as an in-memory data store for learning purposes.

The data will be reset when the application is restarted. A production application would normally use a database such as **MySQL, PostgreSQL, or SQLite**.

## 🎯 Purpose

This project was created as a beginner-level case study to understand how Python list operations can be integrated with **FastAPI REST API endpoints**.

It can be extended in the future by adding:

* Database integration
* Pydantic models
* Patient ID
* Doctor information
* Appointment management
* Input validation
* Exception handling
* Authentication
