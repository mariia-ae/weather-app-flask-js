FROM python:3.11-slim
WORKDIR /app
COPY . .
COPY .env .env
RUN apt-get update && apt-get install -y \
    nodejs \
    npm \
    curl \
    ca-certificates \
    dnsutils
RUN pip install -r backend/requirements.txt
WORKDIR /app/frontend
RUN npm install
RUN npx tsc
WORKDIR /app
EXPOSE 5000
CMD ["python3", "backend/app.py"]
