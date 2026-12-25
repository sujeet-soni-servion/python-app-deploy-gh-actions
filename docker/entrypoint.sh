#!/bin/sh

cd /src

echo "Starting Temptation Application..."

uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload