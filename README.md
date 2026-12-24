# FastAPI Learning Journey & E-Commerce Application

A structured, hands-on repository documenting my journey of learning **FastAPI**, from building my first API endpoint to developing a database-backed E-Commerce application with a React frontend.

This repository combines day-wise learning exercises, API development concepts, MySQL integration, SQL scripts, and a practical full-stack project. Each stage builds on concepts introduced earlier, with an emphasis on understanding how backend APIs are designed, validated, connected to databases, and consumed by a frontend.

> **Repository:** [fast_api_learning](https://github.com/Yash301201/fast_api_learning)  
> **Learning track:** PFS-VSP-006  
> **Primary backend:** Python · FastAPI · Pydantic · MySQL

---

## Table of Contents

- [Overview](#overview)
- [Learning Roadmap](#learning-roadmap)
- [Repository Structure](#repository-structure)
- [Learning Modules](#learning-modules)
- [Featured Project: E-Commerce Application](#featured-project-e-commerce-application)
- [Technology Stack](#technology-stack)
- [Getting Started](#getting-started)
- [Running the Learning Modules](#running-the-learning-modules)
- [Running the E-Commerce Application](#running-the-e-commerce-application)
- [API Documentation and Testing](#api-documentation-and-testing)
- [Database Setup](#database-setup)
- [Environment Variables](#environment-variables)
- [Learning Outcomes](#learning-outcomes)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Overview

FastAPI is a modern Python framework for building APIs. This repository is organized around a progressive learning path:

1. Understand synchronous and asynchronous execution and create a first FastAPI application.
2. Learn HTTP methods, request handling, response models, and Pydantic validation.
3. Build CRUD endpoints and introduce query parameters.
4. Implement search, filtering, sorting, and pagination.
5. Add partial updates and delete operations.
6. Connect FastAPI applications to MySQL and manage database operations.
7. Extend database-backed API functionality and work with configuration.
8. Bring the concepts together in an E-Commerce application with a React frontend.

The day-wise folders preserve individual exercises, while the E-Commerce application provides a larger project structure for frontend and backend development.

## Learning Roadmap

| Stage | Focus | Key concepts |
|---|---|---|
| Day 1 | FastAPI fundamentals | Application instance, first route, sync and async execution |
| Day 2 | HTTP and Pydantic | Request models, validation, GET, POST and PUT |
| Day 3 | Practice module | Reserved for continued learning and exercises |
| Day 4 | Product API | CRUD foundations, search, filters, sorting and pagination |
| Day 5 | Advanced CRUD | PATCH, DELETE, partial updates and request validation |
| Day 6 | MySQL integration | Database connection, environment configuration and SQL operations |
| Day 7 | Database-backed API | MySQL connection handling and API operations |
| Day 8 | E-Commerce API | Products, categories, database queries and catalog operations |

The roadmap reflects the current repository contents. The learning modules are continuously evolving.

## Repository Structure

The following tree reflects the folders and files currently present in the repository. Some nested directories are shown with their committed files; generated dependencies, local environments, and uncommitted files are intentionally excluded.

```text
fast_api_learning/
│
├── day1/
│   └── day1.py
│
├── day2/
│   └── day2.py
│
├── day3/
│   └── day3.py
│
├── day4/
│   └── day4.py
│
├── day5/
│   └── day5.py
│
├── day6/
│   ├── day6.py
│   └── day6api.py
│
├── day7/
│   ├── day7.py
│   └── day7api.py
│
├── day8/
│   └── day8.py
│
├── E-Commerce-React-App/
│   ├── backend/
│   │   └── app/
│   │       ├── database.py
│   │       ├── image_products.py
│   │       ├── main.py
│   │       └── routers/
│   │           └── auth.py
│   │
│   ├── public/
│   │   ├── favicon.svg
│   │   └── icons.svg
│   │
│   ├── src/
│   │   ├── app/
│   │   │   └── store.js
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   └── ProductCard.jsx
│   │   ├── features/
│   │   │   └── wishlistSlice.js
│   │   ├── pages/
│   │   │   ├── AddProduct.jsx
│   │   │   ├── EditProduct.jsx
│   │   │   ├── Home.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Logout.jsx
│   │   │   ├── ProductDetails.jsx
│   │   │   ├── Products.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── VerifyEmail.jsx
│   │   │   └── Wishlist.jsx
│   │   ├── routes/
│   │   │   ├── AppRoutes.jsx
│   │   │   └── ProtectedRoute.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── db.json
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── project.sql
│   ├── vite.config.js
│   └── README.md
│
├── fastapiassignment.pdf
├── requirements.txt
├── tables.sql
└── .gitignore
```

### Root-level files

| File | Purpose |
|---|---|
| `requirements.txt` | Python dependencies for the learning environment |
| `tables.sql` | SQL database and table definitions, including product/category setup |
| `fastapiassignment.pdf` | FastAPI assignment reference |
| `.gitignore` | Files and folders excluded from version control |

## Learning Modules

### Day 1 — Introduction to FastAPI

**File:** `day1/day1.py`

Topics explored:
- Synchronous and asynchronous execution.
- The role of `async` and `await`.
- Running concurrent tasks using Python's `asyncio`.
- Creating a FastAPI application instance.
- Defining a basic GET endpoint.
- Returning JSON responses.

### Day 2 — HTTP Methods and Pydantic

**File:** `day2/day2.py`

Topics explored:
- Pydantic models and data validation.
- Defining request and response data structures.
- Using `BaseModel` and `Field`.
- GET, POST, and PUT operations.
- Creating and retrieving product records.
- Handling missing resources with HTTP exceptions.

### Day 3 — Practice and Continued Learning

**File:** `day3/day3.py`

This folder is present as part of the day-wise learning structure. The current file is empty, so no specific completed topic is claimed for this module.

### Day 4 — Product API: Search, Filtering, Sorting, and Pagination

**File:** `day4/day4.py`

Topics explored:
- Defining product input and response models.
- Creating and retrieving products.
- Query parameter validation using `Query` and `Annotated`.
- Searching products by name.
- Filtering by maximum price and stock availability.
- Sorting products by price.
- Implementing page-based pagination.
- Returning meaningful HTTP errors for missing products.

### Day 5 — Advanced CRUD Operations

**File:** `day5/day5.py`

Topics explored:
- Understanding the difference between PUT and PATCH.
- Updating selected fields instead of replacing the entire resource.
- Validating partial update payloads.
- Rejecting unexpected fields.
- Handling empty or invalid update requests.
- Deleting resources with DELETE.
- Using appropriate HTTP status codes, including 204 No Content.

### Day 6 — MySQL Connectivity and Database-backed APIs

**Files:** `day6/day6.py`, `day6/day6api.py`

Topics explored:
- Connecting Python applications to MySQL.
- Reading database configuration using `python-dotenv`.
- Validating required environment variables.
- Executing SQL queries with MySQL Connector/Python.
- Checking the active database and available tables.
- Managing database connections and cursors.
- Creating FastAPI endpoints backed by MySQL.
- Using parameterized SQL statements.
- Committing and rolling back database transactions.
- Implementing product CRUD operations with persistent storage.

### Day 7 — Extending MySQL-backed API Operations

**Files:** `day7/day7.py`, `day7/day7api.py`

This module continues the database connectivity and API implementation work.

Topics covered in the committed code include:
- Loading database configuration from a local environment file.
- Establishing MySQL connections.
- Using FastAPI dependency injection for database access.
- Reading and writing product records.
- Handling updates and delete operations.
- Managing database transactions and error paths.

### Day 8 — E-Commerce Product and Category API

**File:** `day8/day8.py`

The Day 8 module extends the product API towards a relational product catalog.

Topics represented in the code include:
- Product and category models.
- Pydantic field constraints and model-level validation.
- MySQL database connectivity.
- Retrieving products with category information.
- SQL joins between products and categories.
- Filtering products by category, name, price, and stock.
- Sorting and paginating catalog results.
- Parameterized database queries.
- Handling product lookup and database errors.

---

## Featured Project: E-Commerce Application

**Project directory:** `E-Commerce-React-App/`

The repository also contains an E-Commerce application that brings together backend API development and frontend integration.

### Project Architecture

The application is organized into two main parts:

| Layer | Technologies | Responsibility |
|---|---|---|
| Frontend | React, Vite, Redux Toolkit, Axios | User interface, navigation, application state, and API communication |
| Backend | Python, FastAPI, MySQL Connector/Python | API endpoints, database access, and backend operations |
| Database | MySQL, SQL | Product and category data |
| Supporting tools | npm, ESLint, Git | Development, code quality, and version control |

### Frontend Structure

The React application follows a feature-oriented structure.

- **components/** — Reusable UI components such as the navigation bar and product card.
- **pages/** — Application pages for products, product details, authentication, email verification, and wishlist functionality.
- **routes/** — Route configuration and protected-route handling.
- **features/** — Redux Toolkit slices for application features such as the wishlist.
- **services/** — API communication logic.
- **app/** — Redux store configuration.
- **assets/** and **public/** — Static assets and public resources.

### Backend Structure

The backend currently contains:

- `main.py` — FastAPI application entry point.
- `database.py` — Database-related configuration and connection logic.
- `image_products.py` — Product image-related functionality.
- `routers/auth.py` — Authentication routes.

### Application Areas

The current frontend structure includes pages and components for:

- Product listing and product details.
- Adding and editing products.
- User registration and login.
- Logout and email verification.
- Wishlist management.
- Protected application routes.

The presence of these modules documents the application structure; the exact behavior and integration of each feature may evolve as development continues.

---

## Technology Stack

### Backend

- **Python** — Primary programming language.
- **FastAPI** — API development framework.
- **Pydantic** — Request validation and data serialization.
- **Uvicorn** — ASGI server.
- **MySQL Connector/Python** — MySQL database connectivity.
- **python-dotenv** — Environment-based configuration.

### Frontend

- **React** — Component-based UI development.
- **Vite** — Frontend development and build tooling.
- **Redux Toolkit** — State management.
- **React Redux** — Connecting React components with Redux.
- **React Router** — Client-side routing.
- **Axios** — HTTP communication with backend services.

### Database and Development Tools

- MySQL
- SQL
- Visual Studio Code
- Git and GitHub
- ESLint

## Getting Started

### Prerequisites

Install the following before running the repository:

- Python 3.10 or a compatible Python version.
- pip.
- Node.js and npm for the React application.
- MySQL Server and MySQL Workbench (or another MySQL client).
- Git.

### 1. Clone the Repository

```bash
git clone https://github.com/Yash301201/fast_api_learning.git
cd fast_api_learning
```

### 2. Create and Activate a Python Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Learning Modules

Run a module from the repository root so that its package path is unambiguous.

For example:

```bash
python -m uvicorn day1.day1:app --reload
```

Other examples:

```bash
python -m uvicorn day2.day2:app --reload
python -m uvicorn day4.day4:app --reload
python -m uvicorn day5.day5:app --reload
python -m uvicorn day6.day6api:app --reload
python -m uvicorn day7.day7api:app --reload
python -m uvicorn day8.day8:app --reload
```

Use the module that you want to explore. Not every day-wise file is an API application; for example, `day6.py` and `day7.py` are database connection exercises rather than FastAPI entry points. Day 3 currently contains an empty file.

By default, Uvicorn serves the application at:

`http://127.0.0.1:8000`

## Running the E-Commerce Application

The E-Commerce application has its own frontend and backend directories. Configure the database and environment before starting the services.

### Start the Backend

From the repository root, move into the backend directory:

```bash
cd E-Commerce-React-App/backend
```

The backend entry point is located at `app/main.py`. A typical Uvicorn command for this layout is:

```bash
python -m uvicorn app.main:app --reload
```

The command assumes that the FastAPI instance is named `app` in `app/main.py`. Adjust it if the entry-point variable or import layout changes.

### Start the Frontend

Open a second terminal:

```bash
cd E-Commerce-React-App
npm install
npm run dev
```

Vite prints the local development URL in the terminal after startup.

> **Note:** Check the backend's configured host, port, CORS settings, and frontend API base URL before testing end-to-end integration. The frontend and backend must point to the same API address.

## API Documentation and Testing

FastAPI automatically generates interactive API documentation for a running application.

Once the backend is running, open:

| Documentation | URL |
|---|---|
| Swagger UI | `http://127.0.0.1:8000/docs` |
| ReDoc | `http://127.0.0.1:8000/redoc` |
| OpenAPI schema | `http://127.0.0.1:8000/openapi.json` |

Use Swagger UI to inspect available endpoints, submit request payloads, and review response formats and validation errors.

## Database Setup

The repository includes SQL scripts for setting up and working with the E-Commerce database.

### Root-level SQL script

The root `tables.sql` script creates the `E_commerce_shop` database and includes product/category table definitions and sample SQL operations.

Run it using MySQL Workbench or the MySQL command-line client after reviewing the statements.

### E-Commerce project SQL script

The project also includes:

`E-Commerce-React-App/project.sql`

This script is maintained separately for the E-Commerce frontend/backend project database.

Review the script and configure the matching database name and credentials in the backend environment before running the application.

## Environment Variables

Database credentials should be stored locally and must not be committed to GitHub.

For the day-wise MySQL modules, the code reads a `.env` file from the corresponding module directory. For example, the Day 6 and Day 7 scripts look for:

`day6/.env` and `day7/.env`

A typical configuration uses the following keys:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=E_commerce_shop
```

Use the database name and settings expected by the particular module or project. The main E-Commerce backend may have its own configuration-loading logic, so check `E-Commerce-React-App/backend/app/database.py` and the backend source before creating its environment file.

**Security practices:**
- Never commit real database passwords, API keys, or secret tokens.
- Keep local `.env` files out of version control.
- Provide an `.env.example` with placeholder values when documenting required configuration.
- Use restricted database accounts instead of administrative credentials for application access.

## Learning Outcomes

Through this repository, I am progressively developing practical skills in:

- Building REST APIs using FastAPI.
- Understanding synchronous and asynchronous Python execution.
- Defining request and response schemas with Pydantic.
- Implementing CRUD operations and HTTP status codes.
- Validating path and query parameters.
- Building search, filtering, sorting, and pagination features.
- Connecting Python applications to MySQL.
- Using parameterized SQL queries and database transactions.
- Organizing backend code into application and router modules.
- Connecting a React frontend to backend APIs.
- Managing frontend state with Redux Toolkit.
- Structuring and maintaining a multi-folder software project.

## Future Improvements

Planned areas for continued development include:

- Expand the day-wise modules with additional FastAPI concepts.
- Add automated API tests using pytest and FastAPI's test client.
- Improve backend configuration and environment documentation.
- Strengthen database schema and error-handling practices.
- Add API versioning and more modular routers.
- Document authentication and authorization flows.
- Improve frontend/backend integration and deployment documentation.
- Add screenshots and API examples as the application stabilizes.

## Author

**Yashaswi (Yash301201)**

- GitHub: [@Yash301201](https://github.com/Yash301201)
- Repository: [fast_api_learning](https://github.com/Yash301201/fast_api_learning)

---

This repository is part of my continuous learning journey in Python backend development, API engineering, database integration, and full-stack application development.

If you find the learning structure useful, feel free to explore the code and share suggestions.
