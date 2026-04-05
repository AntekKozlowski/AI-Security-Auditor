FROM python:3.11-slim

RUN apt-get update && \
    apt-get install -y git && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN git clone https://github.com/AntekKozlowski/AI-Security-Auditor.git .

RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p reports

ENTRYPOINT ["python", "main.py"]