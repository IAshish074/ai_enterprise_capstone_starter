FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p logs models artifacts && \
    python -m scripts.data_ingestion && \
    python -m scripts.train

ENV PORT=3000
ENV TEST_MODE=0

EXPOSE 3000

CMD ["python", "run_app.py"]
