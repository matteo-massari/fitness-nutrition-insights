FROM python:3.11-slim

WORKDIR /app

COPY src/gateway .
COPY utility ./utility

RUN pip install "fastapi[all]==0.116.1"
RUN pip install "uvicorn[standard]==0.35.0"
RUN pip install "minio==7.2.16"
RUN pip install "confluent-kafka==2.11.1"
RUN pip install "pydantic==2.11.7"
RUN pip install "duckdb==1.3.2"
RUN pip install "pyarrow==21.0.0"
RUN pip install "numpy==2.3.3"
RUN pip install "deltalake==1.1.4"
RUN pip install "psycopg[binary]==3.2.10" "bcrypt==4.3.0"


CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]