# Enterprise AI Operations Platform (EAOP)

This repository contains the initial scaffold for an enterprise-grade AI platform that combines FastAPI, multi-agent planning, and a simple frontend demo.

## Structure

- backend/: FastAPI service and agent skeleton
- frontend/: Simple demo UI for testing the API

## Quick start

1. Install backend dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. Start the API:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
3. Open the frontend file in a browser or serve it with a static file server.
