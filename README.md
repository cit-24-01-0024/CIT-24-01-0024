# CCS3308 - Docker Web Application

## 1. Application Description

This project is a Docker-based web application developed for
CCS3308 - Virtualization and Containers.

The application consists of two services:
- Flask Web Application
- Redis

The Flask application communicates with Redis to store the
number of visits.

## 2. Requirements

- Docker Desktop
- Docker Compose
- Git
- Git Bash
- Web Browser

## 3. Services

### Web Service

- Technology: Flask
- Container: week6-web
- Port: 5000

### Redis Service

- Technology: Redis
- Container: week6-redis
- Port: 6379

## 4. Network

Both services communicate through the Docker network.

Network name:

week6-docker-assignment_app-network

The network allows the Flask web container to communicate
with the Redis container.

## 5. Persistent Volume

Redis uses the named volume:

week6-docker-assignment_redis-data

The volume allows Redis data to remain available after
the containers are stopped.

## 6. Prepare

Run:

./prepare-app.sh

This builds the Docker image and prepares the application
resources.

## 7. Start

Run:

./start-app.sh

Open the application in a web browser:

http://localhost:5000

## 8. Stop

Run:

./stop-app.sh

The application stops without deleting persistent data.

## 9. Remove

Run:

./remove-app.sh

This removes the containers, network, volume and locally
built images.

## 10. Container Configuration

### Flask Web Container

- Container name: week6-web
- Image: week6-docker-assignment-web
- Port: 5000
- Application: Flask

### Redis Container

- Container name: week6-redis
- Image: redis:7-alpine
- Port: 6379
- Persistent volume: week6-docker-assignment_redis-data

## 11. Container List

The application uses two containers:

1. week6-web
2. week6-redis

The Flask web application runs in the web container, while
Redis runs in a separate Redis container.

## 12. Browser Access

After starting the application, open:

http://localhost:5000

The webpage displays:

- Docker Web Application
- CCS3308 - Virtualization and Containers
- Application is running successfully!
- Number of visits

Refreshing the page increases the visit count.

## 13. Example Workflow

Prepare the application:

./prepare-app.sh

Start the application:

./start-app.sh

Open the browser:

http://localhost:5000

Stop the application:

./stop-app.sh

Start the application again:

./start-app.sh

The Redis visit count remains persistent because the
application uses a named Docker volume.

Remove the application resources when finished:

./remove-app.sh

## 14. Project Structure

```text
Week6-Docker-Assignment/
│
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── docker-compose.yaml
├── prepare-app.sh
├── start-app.sh
├── stop-app.sh
├── remove-app.sh
└── README.md
