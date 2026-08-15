FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browsers
RUN playwright install chromium
RUN playwright install-deps chromium

COPY . .

RUN pip install -e .

EXPOSE 8000

CMD ["uvicorn", "rose.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
