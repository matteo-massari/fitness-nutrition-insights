FROM python:3.11
WORKDIR /app


COPY src/data_generator/sensors/sensor_coherent_simulator/ .
COPY utility ./utility

RUN pip install "paho-mqtt==2.1.0" "psycopg[binary]==3.2.10" "bcrypt==4.3.0" "boto3==1.40.30" "pytz==2025.2" "redis==6.4.0" "pandas==2.3.2"
CMD ["python", "sensor_coherent_simulator.py"]