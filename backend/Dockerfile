FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---- add these two lines ----
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*
# -----------------------------

COPY . .

# Ensure start.sh is executable
RUN chmod +x start.sh

CMD ["./start.sh"]