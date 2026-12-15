# Student API with Custom Errors

Module 5 exercise: custom exception classes and handlers instead of raising `HTTPException` everywhere.

```
student-errors-api/
├── app/
│   ├── main.py          ← registers the handlers with app.add_exception_handler()
│   ├── exceptions.py    ← NotFoundError, DuplicateError, AppValidationError + their handlers
│   ├── database.py
│   ├── models/student.py
│   ├── schemas/student.py
│   └── routers/students.py
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

## Errors

Every custom error comes back in the same format:

```json
{"error": "Not Found", "message": "Student with id 99 not found", "status_code": 404}
```

| Exception | Status | When |
|---|---|---|
| `NotFoundError` | 404 | GET or DELETE a student that doesn't exist |
| `DuplicateError` | 409 | POST with an email that's already taken |
| `AppValidationError` | 422 | POST with an email that doesn't end in `.edu` (a school rule Pydantic doesn't check) |
