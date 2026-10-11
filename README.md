# Personal Care Intelligence Platform

An AI-assisted Personal Care Intelligence Platform that helps users
understand their personal-care needs, receive personalized
recommendations, build routines, track progress, and improve their
personal-care journey over time.

## Project Status

🚧 Under Development

The project is being developed incrementally. Not all listed modules
are implemented yet.

## Project Goals

The platform aims to provide a personalized personal-care experience by
combining user assessments, product intelligence, environmental context,
recommendation algorithms, and progress tracking.

Recommendations will consider relevant user preferences, budget,
product compatibility, and available environmental information.

The platform is intended for personal-care guidance, not medical
diagnosis.

## Core Modules

The planned modules include:

- User Profile
- Personal Care Assessment
- Product Intelligence
- AI Recommendations
- Environmental Intelligence
- Image Analysis
- Routine Builder
- Personal Roadmap
- Progress Tracking
- Ingredient Intelligence
- Product Compatibility
- Deals & Notifications
- AI Chatbot

These modules will be implemented and integrated in stages.

## Technology Stack

### Backend
- Python
- Flask

### Database
- MySQL

### Machine Learning and AI
- Scikit-learn
- CNN / Deep Learning
- Cosine Similarity

### Frontend
- HTML
- CSS
- JavaScript
- Bootstrap

### Development and Testing
- Git
- GitHub
- pytest

Some technologies will be integrated as development progresses.

## Project Structure

```text
personal-care-intelligence-platform/
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── docs/
│   ├── PRD.md
│   ├── ARCHITECTURE.md
│   ├── DESIGN.md
│   ├── RULES.md
│   ├── TASK.md
│   └── MEMORY.md
└── tests/
    └── test_app.py
```

The `tests/` directory contains the automated tests for the application.

## Prerequisites

Install the following tools:

- Python 3.11 or another Python version supported by the project's
  dependencies
- Git
- A code editor such as Visual Studio Code

MySQL will be required when database integration is implemented.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ved-Chordia/personal-care-intelligence-platform.git
cd personal-care-intelligence-platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env` if the application requires environment
variables.

Keep personal credentials and secret keys in `.env`.

**Never commit `.env` or other files containing real credentials to GitHub.**

The `.env.example` file should contain placeholder values only.

## Running the Application

Start the Flask application:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The application is currently under development. Available pages and
endpoints may change as modules are implemented.

## Automated Tests

After the initial automated tests have been created, run:

```bash
python -m pytest tests/test_app.py -v
```

Tests should be run before submitting changes for review.

## Git Workflow

The `main` branch should contain the stable version of the project.

Team members should:

1. Clone the repository.
2. Create or switch to their assigned feature branch.
3. Make changes related to their assigned tasks.
4. Test their changes.
5. Commit and push their branch.
6. Open a pull request to `main`.
7. Review and resolve feedback before merging.

Avoid committing directly to `main`.

Example:

```bash
git checkout -b feature/your-feature-name
git add .
git commit -m "Describe your changes"
git push -u origin feature/your-feature-name
```

Before committing, check that `.env`, virtual environments, and other
generated or sensitive files are not included.

## Documentation

Read the project documentation before implementing a new module:

- [Product Requirements](docs/PRD.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Design System](docs/DESIGN.md)
- [Development Rules](docs/RULES.md)
- [Task Tracker](docs/TASK.md)
- [Project Memory and Development Log](docs/MEMORY.md)

## Team

This project is being developed collaboratively by a four-member team.

Each team member should work on assigned tasks, follow the development
rules, update the task tracker, and communicate integration issues
before merging changes.

## Current Development Focus

The initial development stages focus on:

- Establishing the Flask application foundation
- Configuring the development environment
- Adding basic automated tests
- Preparing database integration
- Building modules incrementally
- Maintaining project documentation and task tracking

Features should be marked as implemented only after their code,
integration, and relevant tests have been verified.