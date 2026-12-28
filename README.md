# MoneyManager

MoneyManager is my first full-stack pet project, showcasing how a minimalist Python Streamlit frontend, a Java Spring Boot REST API, and a MySQL database work together. Everything is fully containerized with Docker Compose for reproducible, one-command local deployment. The setup also includes phpMyAdmin as an optional `dev` profile tool for easy browser-based database management.

Since the app runs in the browser, it can also be accessed from a smartphone or any other device on the same local network by replacing localhost with the local IP address of the PC running Docker.

## Architecture Overview

- **Frontend (`Python` / `Streamlit`):** A minimalist, browser-based UI that captures user input and communicates with the backend via REST requests.
- **Backend (`Java` / `Spring Boot`):** Exposes RESTful endpoints, handles business logic, validates data, and manages database persistence.
- **Database (`MySQL`):** Stores application data persistently using Docker volumes.
- **Database Admin (`phpMyAdmin`):** Included in the optional `dev` profile for easy browser-based inspection and management of the SQL database.
- **Infrastructure (`Docker Compose`):** Orchestrates all services, networking, environment variables, and profile-based tooling.





## Quick Start


### 0. Before you start
make sure Docker is installed by checking its version:

```bash
docker --version
docker compose version
```

### 1. Clone the repository
```bash
git clone https://github.com/rt-dev-lab/MoneyManager.git
cd MoneyManager
```

### 2. Configure environment variables
```bash
cp .env.example .env
```

### 3. Build and run with Docker Compose
```bash
docker compose build
docker compose up -d
```

#### Optional: Run with the `dev` profile (includes phpMyAdmin) default port 8081
```bash
docker compose --profile dev build
docker compose --profile dev up
```

### 4. Open in your Browser
Open any web browser and navigate to http://localhost:<PORT> (by default: http://localhost:8501).

## AI Usage
AI tools were used as a coding assistant during development (e.g., for boilerplate code, debugging, and documentation). All architectural decisions and final integrations were reviewed and tested manually.