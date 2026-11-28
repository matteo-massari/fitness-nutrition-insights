FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN pip install "streamlit==1.49.1"
RUN pip install "psycopg[binary]==3.2.10"
RUN pip install "bcrypt==4.3.0"
RUN pip install "pycountry==24.6.1"

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

COPY utility ./utility

