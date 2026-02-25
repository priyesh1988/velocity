
FROM python:3.11-slim
WORKDIR /app
COPY internal/api/app.py app.py
RUN pip install fastapi uvicorn pyjwt
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
