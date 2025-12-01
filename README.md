# Simplified Online Exam System

A dual-end online exam system with student and teacher interfaces, designed for local network deployment supporting 100 concurrent users.

## Features

- **Dual Interface**: Separate student and teacher portals
- **Core Exam Functions**: Question management, exam creation, test taking
- **Local Network Deployment**: Designed for intranet environment
- **Concurrent Support**: Stable support for 100 concurrent users
- **Technology Stack**: Vue3 + Spring Boot + MySQL + Redis

## Architecture

- **Frontend**: Vue3 + Element Plus
- **Backend**: Spring Boot 3.x
- **Database**: MySQL 8.0
- **Cache**: Redis 7.x
- **Deployment**: Docker containerization

## Setup

1. Install Docker and Docker Compose
2. Build the frontend: `cd frontend && npm install && npm run build`
3. Build the backend: `cd backend && mvn clean package -DskipTests`
4. Start services: `docker-compose up -d`

## Project Structure

```
exam-system/
├── backend/          # Spring Boot application
├── frontend/         # Vue3 application
├── docker-compose.yml
└── docs/             # Documentation
```
