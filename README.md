# DevOps IT Incident Tracker

A REST API for managing IT infrastructure incidents, integrated with an automated Jenkins CI pipeline.

## Project Overview

This project demonstrates practical DevOps concepts, including Linux system administration, REST API development, source control, automated testing, dependency management and build automation.

The application provides a lightweight incident management system for IT support and infrastructure teams.

## Technology Stack

- Ubuntu Server 22.04
- Python
- Flask
- SQLite
- Jenkins
- Git and GitHub
- Pytest
- Requests
- Gunicorn

## Features

- IT incident management with CRUD operations.
- Incident priority and status management.
- Persistent SQLite database.
- Health check endpoint.
- Input validation and application logging.
- Automated API testing.
- HTTP smoke testing.
- Jenkins Pipeline as Code.
- Automatic builds triggered by Git changes.
- Build artifact generation and archiving.

## Architecture

Developer → GitHub → Jenkins → Validation → Testing → Packaging

## Local Installation

```bash
git clone https://github.com/YOUR_USERNAME/devops-incident-tracker.git

cd devops-incident-tracker

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

python app.py
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application information |
| GET | /health | Service health check |
| GET | /incidents | List incidents |
| POST | /incidents | Create an incident |
| GET | /incidents/{id} | Retrieve an incident |
| PATCH | /incidents/{id} | Update incident status |
| DELETE | /incidents/{id} | Delete an incident |

## Automated Testing

```bash
python -m pytest -v
```

## Jenkins Pipeline

The Jenkinsfile defines seven automated stages:

1. Checkout
2. Environment Validation
3. Install Dependencies
4. Code Validation
5. Automated Tests
6. Smoke Test
7. Package Application

## Future Improvements

- Docker containerization.
- PostgreSQL database integration.
- API authentication and authorization.
- Infrastructure provisioning using Terraform.
- Monitoring with Prometheus and Grafana.
- Automated deployment to a cloud environment.

## Author

Federico Martín Medina

IT Infrastructure & Cloud | IT Support Engineering | DevOps & Automation

GitHub: https://github.com/fede3500

Portfolio: https://fede3500.github.io/portfolio/

## Disclaimer

This project was developed as an educational DevOps lab and is not intended for production use without additional security, authentication and deployment controls.
