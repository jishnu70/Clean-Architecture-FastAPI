# Clean Architecture FastAPI - Learning Project

A comprehensive learning project demonstrating both **Clean Architecture** principles and **Docker containerization** in FastAPI with JWT authentication and task management functionality. This project is designed to showcase proper separation of concerns, dependency inversion, maintainable code structure, and modern deployment practices.

## 🏗️ Architecture Overview

This project follows **Clean Architecture** principles with clear separation between layers:

```
├── src/
│   ├── domain/              # 🏛️ Business Logic (Core)
│   │   ├── entities/        # Business entities
│   │   ├── exceptions/      # Domain exceptions
│   │   └── repository/      # Repository interfaces
│   ├── application/         # 🔄 Use Cases (Business Rules)
│   │   ├── dto/            # Data Transfer Objects
│   │   ├── services/       # Service interfaces
│   │   └── useCases/       # Application business logic
│   ├── infrastructure/      # 🔌 External Concerns
│   │   ├── database/       # Database connection & models
│   │   ├── repositories/   # Repository implementations
│   │   └── services/       # Service implementations
│   └── presentation/        # 🌐 API Layer
│       ├── routes/         # FastAPI route handlers
│       ├── container.py    # Dependency injection
│       └── dependencies.py # Authentication dependencies
```

## ✨ Features

- **User Authentication**: JWT-based registration and login
- **Task Management**: CRUD operations for user tasks
- **Clean Architecture**: Proper separation of concerns
- **Docker Integration**: Containerized application and services
- **Dependency Injection**: Loose coupling between layers
- **Error Handling**: Domain-specific exceptions
- **Database Integration**: SQLAlchemy ORM with PostgreSQL support

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- PostgreSQL database
- Docker (optional)

### Environment Setup

1. **Clone the repository**
```bash
git clone https://github.com/jishnu70/Clean-Architecture-FastAPI.git
cd clean-architecture-fastapi
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
Using `uv`:
   ```bash
   uv sync
   ```
   Or with `pip`:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
Create a `.env` file in the root directory:
```env
DATABASE_URL=sqlite:///./data.db
SECRET_KEY=your-super-secret-jwt-key
JWT_ALGORITHM=HS256
```

### Running the Application

**Development Mode:**
```bash
uvicorn src.main:app --reload
```

**Production Mode:**
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

Interactive API docs: `http://localhost:8000/docs`

## 🐳 Docker Setup

This project includes Docker configuration for both **learning Docker concepts** and **easy deployment**.

### Using Docker Compose

1. **Create your docker-compose.yml and Dockerfile** (configure according to your needs)

2. **Run with Docker**
```bash
docker-compose up --build
```

### Docker Learning Benefits:
- **Consistent Environment**: Same setup across development, testing, and production
- **Isolation**: Application runs in isolated containers
- **Scalability**: Easy to scale services independently
- **Dependency Management**: All dependencies packaged within containers
- **Quick Setup**: One command to get entire stack running

## 📚 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login (returns JWT token)

### Tasks (Protected Routes)
- `GET /task/` - Get all user tasks
- `POST /task/` - Create new task
- `GET /task/{task_id}` - Get task by ID
- `GET /task/by-name/{task_name}` - Get task by name
- `PUT /task/{task_id}` - Update task
- `DELETE /task/{task_id}` - Delete task

## 🎯 Learning Objectives

This project demonstrates both **Clean Architecture** and **Docker** concepts:

### Clean Architecture Learning:
1. **Domain-Driven Design**: Entities with business rules
2. **Dependency Inversion**: Abstract interfaces with concrete implementations
3. **Separation of Concerns**: Each layer has a single responsibility
4. **SOLID Principles**: Especially Single Responsibility and Dependency Inversion
5. **Clean Code**: Readable, maintainable, and testable code
6. **JWT Authentication**: Secure API endpoints
7. **Error Handling**: Custom exceptions and proper HTTP responses

### Docker Learning:
1. **Containerization**: Packaging applications with dependencies
2. **Multi-service Architecture**: Application + Database containers
3. **Environment Configuration**: Managing config across environments
4. **Service Communication**: Container networking and inter-service communication
5. **Volume Management**: Persistent data storage
6. **Docker Compose**: Orchestrating multiple services
7. **Development vs Production**: Different Docker configurations

## 🏛️ Architecture Layers Explained

### Domain Layer (Core Business Logic)
- **Entities**: `User`, `Task` - Core business objects
- **Repositories**: Abstract interfaces for data persistence
- **Exceptions**: Domain-specific error types

### Application Layer (Use Cases)
- **Use Cases**: `UserUseCases`, `TaskUseCase` - Application business rules
- **DTOs**: Data transfer objects for layer communication
- **Services**: Abstract interfaces for external services

### Infrastructure Layer (Technical Details)
- **Database**: SQLAlchemy models and connection management
- **Repositories**: Concrete implementations of domain interfaces
- **Services**: JWT authentication, password hashing implementations

### Presentation Layer (API Interface)
- **Routes**: FastAPI endpoint handlers
- **Dependencies**: Authentication and dependency injection
- **Schemas**: Pydantic models for request/response validation

## 🧪 Key Benefits Demonstrated

### Clean Architecture Benefits:
- **Testability**: Easy to unit test business logic in isolation
- **Maintainability**: Changes in one layer don't affect others
- **Flexibility**: Easy to swap implementations (e.g., database, authentication)
- **Scalability**: Clear structure supports growing complexity
- **Independence**: Business logic independent of frameworks

### Docker Benefits:
- **Portability**: "Works on my machine" problem solved
- **Consistency**: Same environment everywhere
- **Isolation**: Dependencies don't conflict
- **Scalability**: Easy horizontal scaling
- **DevOps Ready**: Foundation for CI/CD pipelines

## 📝 Notes for Learners

### Clean Architecture Concepts:
- Study how dependencies flow **inward** (from outer to inner layers)
- Notice how the domain layer has **zero dependencies** on external frameworks
- Observe how **interfaces** enable easy testing and swapping of implementations
- See how **DTOs** prevent tight coupling between layers
- Understand how **use cases** orchestrate business workflows

### Docker Concepts:
- Learn how **containers** encapsulate applications and dependencies
- Understand **Docker Compose** for multi-service applications
- Practice with **environment variables** for configuration management
- Explore **volume mapping** for persistent data storage
- Experiment with **container networking** and service discovery

## 🚧 Future Enhancements

### Clean Architecture Improvements:
- [ ] Add comprehensive unit tests
- [ ] Implement logging and monitoring
- [ ] Add API versioning
- [ ] Implement pagination for tasks
- [ ] Add task categories and priorities
- [ ] Implement soft deletes
- [ ] Add API rate limiting

### Docker Improvements:
- [ ] Multi-stage Docker builds for optimization
- [ ] Health checks for containers
- [ ] Docker secrets management
- [ ] Production-ready Docker configurations
- [ ] Container orchestration with Kubernetes
- [ ] CI/CD pipeline integration

## 🤝 Contributing

This is a dual-purpose learning project for both Clean Architecture and Docker. Feel free to:
- Ask questions about the architecture patterns
- Experiment with Docker configurations
- Suggest improvements for either aspect
- Add tests or documentation
- Try different deployment strategies

---

**Happy Learning!** 🎓

*This project is designed to teach both Clean Architecture principles and Docker containerization through practical implementation. Focus on understanding the separation of concerns, dependency flow, and containerization benefits rather than just the functionality.*
