# Use the official Python 3.12 image as the base
FROM python:3.12-slim

LABEL name="SemProject"
WORKDIR /app
COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5100

CMD ["python3", "application.py", "sqlite:///gunsmith.db"]

