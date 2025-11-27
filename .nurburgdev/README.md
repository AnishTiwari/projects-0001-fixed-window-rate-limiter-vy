---
title: "a dummy email server"
tags:
  - postgresql
  - redis
summary: "dummy email server to show implementation of ratelimitter"
author: Anunay Biswas
authorTitle: founder, nurburg.dev
authorLink: https://www.linkedin.com/in/anunay-biswas-26206539/
publishedOn: 2025-09-04
published: false
---

## Development Setup

### FastAPI Development

1. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Setup**

   ```bash
   cp .env.dev .env
   ```

3. **Run Development Server**

   ```bash
   uvicorn main:app --reload --host 0.0.0.0--port 8000
   ```

4. **API Documentation**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Database Services

### Database Initialization

If you need to initialize your database schema, you can use the `init.sql` file:

- Edit `init.sql` to add your database schema, tables, and indexes
- Run the SQL file against your database to set up the initial structure

### PostgreSQL

- **Host**: postgres
- **Port**: 5432
- **Database**: dummy-email-server
- **User**: dummy-email-server
- **Password**: password

### Redis

- **Host**: redis
- **Port**: 6379
- **Database**: 0

## Development Workflow

1. Make your changes to the code
2. Test locally using the development server
3. Ensure all tests pass
4. Deploy using the production configuration

## Production Deployment

The application uses `.env.prod` for production environment variables with Kubernetes service names for database connections.
