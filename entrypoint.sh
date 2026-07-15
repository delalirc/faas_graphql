#!/bin/sh
echo "Starting FastAPI application..."
uvicorn app.config.fastapi_app:create_app --factory --host 0.0.0.0 --port 9000 --reload

tail -f /dev/null
