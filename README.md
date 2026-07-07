# 🌿 Medicinal Plant REST API

A RESTful API built with **FastAPI**, **MySQL**, and **SQLAlchemy** for managing medicinal plant records.

## Features

- Create a plant
- View all plants
- View a single plant
- Update a plant
- Delete a plant

## Technologies

- FastAPI
- Python 3.12
- MySQL
- SQLAlchemy
- Pydantic
- Uvicorn

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/medicinal-plant-rest-api.git

cd medicinal-plant-rest-api

python -m venv venv

source venv/bin/activate      # macOS/Linux

pip install -r requirements.txt

uvicorn app:app --reload
```

## API Documentation

After starting the server:

http://127.0.0.1:8000/docs

## Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | /plants | Get all plants |
| GET | /plants/{id} | Get one plant |
| POST | /plants | Add a plant |
| PUT | /plants/{id} | Update a plant |
| DELETE | /plants/{id} | Delete a plant |

## Sample JSON

```json
{
  "name": "Tulsi",
  "scientific_name": "Ocimum tenuiflorum",
  "medicinal_use": "Used to treat cold and cough"
}
```