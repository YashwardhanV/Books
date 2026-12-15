FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /lab
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY health.py .
USER 10001:10001
CMD ["uvicorn","health:app","--host","0.0.0.0","--port","8000"]
