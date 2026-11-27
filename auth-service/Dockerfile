FROM python:3.9-slim
WORKDIR /app
RUN pip install psycopg2-binary
COPY app.py .
EXPOSE 8081
CMD ["python", "app.py"]