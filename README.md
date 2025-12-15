# Postman Demo API (FastAPI)

## Overview
This is a simple **FastAPI backend** designed to demonstrate **API testing concepts using Postman**.  
It allows creating, retrieving, and deleting users. The project is meant for **functional and automated API testing**, including positive and negative test cases.

---

## Features
- **Health check endpoint** (`GET /health`) to verify API availability.
- **Create user** (`POST /users`) with UUID and validation.
- **Retrieve all users** (`GET /users`).
- **Delete user** (`DELETE /users/{user_id}`) with proper error handling.
- Demonstrates **positive and negative testing**.
- Supports **Postman automated tests** and **test chaining**.
- Uses **environment variables** for flexible URLs.

---

## Requirements
- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic

Install dependencies:

```bash
pip install -r requirements.txt
