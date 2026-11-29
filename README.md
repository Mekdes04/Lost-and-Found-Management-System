# Lost and Found Management System API

## Project Overview
The Lost and Found Management System API is a Python application built with FastAPI. It supports user account management and the recording, searching, updating, claiming, and removal of lost and found item records.

## Technologies
- Python
- FastAPI
- Uvicorn
- Postman

## Installation
Open a terminal in this project folder and install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the API
Start the development server:

```bash
python -m uvicorn fastapi_app:app --reload
```

The API runs locally at `http://127.0.0.1:8000`.

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Features
### Account management
- Create an account with a name, password, and secret word.
- Log in using an account name and password.
- Verify account recovery details.
- Reset a password after the secret word is verified.

### Item management
- Report a lost item.
- Register a found item.
- View all items or filter by lost/found type.
- Retrieve one item by its ID.
- Search item names, categories, descriptions, and locations.
- Fully update an item with PUT.
- Partially update an item with PATCH.
- Delete an item.
- Claim an eligible found item.
- View item statistics.

## API Endpoints
- `GET /` — API welcome message.
- `POST /create-account` — Create an account.
- `POST /login` — Log in.
- `POST /forgot-password` — Verify recovery details.
- `PUT /reset-password` — Reset a password.
- `POST /report-lost-item` — Report a lost item.
- `POST /register-found-item` — Register a found item.
- `GET /items?item_type=all|lost|found` — View or filter items.
- `GET /item?item_id=1` — Retrieve one item by ID.
- `GET /search-items?keyword=bag` — Search items.
- `PUT /update-item?item_id=1` — Fully update an item.
- `PATCH /update-item?item_id=1` — Partially update an item.
- `DELETE /delete-item?item_id=1` — Delete an item.
- `POST /claim-item?item_id=1` — Claim a found item.
- `GET /statistics` — View system statistics.

## Data Storage
The FastAPI version uses Python lists and dictionaries in memory. It does not use an external database. Users and items are cleared when the server process restarts.

## Testing
The Postman collection is included as `postman_collection.json`. It contains prepared requests for the API endpoints, including success and failure examples. Run requests in a sensible order because the API stores data in memory and some requests depend on accounts or items created earlier.

## Project Files
- `fastapi_app.py` — FastAPI application.
- `lost_and_found.py` — Original procedural version.
- `requirements.txt` — Python dependencies.
- `postman_collection.json` — Postman requests.
- `README.md` — Project documentation.

## Important Note
The sample account feature stores passwords directly in memory for this educational project. Do not use real or reused passwords.
