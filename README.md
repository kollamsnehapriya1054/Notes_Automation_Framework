# Notes Automation Framework

## Project Overview

It is a Hybrid UI + API Test Automation Framework with:

- Selenium with Python
- Pytest
This is a selenium Grid Server (Selenium Grid) implementation using docker containers.Create a Selenium Grid using Docker.Make a Selenium Grid with a Docker.
- Jenkins CI/CD
pytest-xdist is used for parallel execution: To enable parallel execution, use pytest-xdist.
- Agentic Automation Concepts
Understanding of concepts around MCP (Model Context Protocol)
- Allure Reporting

Notes Application: is played out.
https://practice.expandtesting.com/notes/app

---

# Tech Stack

| Technology | Usage |
|---|---|
| Python | Programming Language |
| Selenium | UI Automation |
| Pytest | Test Framework |
| Requests | API Automation |
The name of the image is used for identifying the container.It is given the name of the image.
Distributed Parallel Execution Selenium Grid -
| Jenkins | CI/CD Pipeline |
| Allure | Reporting |
| pytest-xdist | Parallel Execution |
Logically go over the test again if the decision (default: | pytest-rerunfailures:): is true.

---

# Project Structure

```text
notes_automation_framework/
│
├── api/
├── config/
├── fixtures/
├── pages/
├── tests/
│   ├── api/
│   ├── ui/
│   ├── hybrid/
│
├── utils/
│   ├── retry_helper.py
│   ├── wait_helper.py
│   ├── self_healing.py
│   ├── llm_testdata_generator.py
│   ├── failure_analyzer.py
│   ├── locator_suggester.py
│
├── screenshots/
├── logs/
├── allure-results/
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── Jenkinsfile
└── README.md
```

---
# SECTION 1 — Manual Testing

In Section 1, the next products have been delivered:

- Manual Test Plan
- Test Scenarios
- Test Cases
This is a requirement traceability matrix (RTM).
- Defect Reporting
- Excel Documentation

Section 1 Deliverable:
- `Project Section 1.xlsx`

---

The Hybrid Automation Framework is the next section.The next section is 
# SECTION2 — Hybrid Automation Framework.

## Framework Features

Hybrid UI + API Automation.
What is the meaning of the following term: - Page Object Model (POM)
- Selenium UI Automation
Using requests to make API tests.API Testing: using Requests.
Validates the API + UI together.- API Only Validation
- Parallel Test Execution
- Allure Reporting

---

# Test Coverage

## UI Tests

| Test Case |
|---|
| Valid Login |
| Invalid Login |
| Create Note |
| Empty Note Validation |

---

## API Tests

| Test Case |
|---|
| Get Notes |
| Invalid Login API |
| Invalid Token Validation |
| Delete Invalid Note |

---

## Hybrid Tests

| Test Case |
|---|
Generate Note in UI & Validate in API |
Remove Note using API & validate in UI |

---
# SECTION 3
In this chapter we will explore parallel execution of selenium tests and selenium grid.

## Implemented Features

A few pytest features that can be used for parallel testing:
- Selenium Grid using Docker
- Distributed Browser Execution
- Two Chrome Nodes
- Remote WebDriver Execution

---

# Docker Selenium Grid Setup

## Start Selenium Grid

```bash
docker-compose up -d
```

---

## Verify Running Containers

```bash
docker ps
```

Expected Containers:

- selenium-hub
- chrome1
- chrome2

---

## Selenium Grid UI

```text
http://localhost:4444/ui
```

---

## Live Node Execution

```text
http://localhost:7901
http://localhost:7902
```

---

# Run Parallel Execution

```bash
pytest -v -n 2
```

---

Use rerun to:

```bash
pytest -v -n 2 --reruns 2
```

---

# Stop Selenium Grid

```bash
docker-compose down
```

---
# 3.2 Jenkins CI/CD Integration

## Implemented Features

- Jenkins Pipeline
- Automated Dependency Installation
- Selenium Grid Startup
- Parallel Test Execution
- Artifact Archiving
- Docker Integration

---

# Jenkins Pipeline Steps

1. Install Dependencies
2. Start Selenium Grid
3. Run Parallel Tests
4. Generate Reports
5. Archive Artifacts
6. Stop Selenium Grid

---

# Start Jenkins

Open Browser:

```text
http://localhost:8080
```

---

# Jenkins Build Commands

Pipeline automatically executes:

```bash
pip install -r requirements.txt
```

```bash
docker-compose up -d
```

```bash
pytest -v -n 2 --alluredir=allure-results
```

```bash
docker-compose down
```

---

# Jenkins Features

- Automated Execution
- CI/CD Integration
- Parallel Execution
- Selenium Grid Integration
- Allure Reporting
- Artifact Upload

---

# 3.3 Agentic Automation

## Implemented Agentic Components

### 1. Self-Healing Locators

File:
```text
utils/self_healing.py
```

Purpose:
- Uses fallback locators
- Prevents locator failures
- Improves automation stability

---

### 2. Auto-Retry Mechanism

File:
```text
utils/retry_helper.py
```

Purpose:
- Retries flaky operations
- Handles temporary failures
- Improves reliability

---

### 3. Intelligent Waiting System

File:
```text
utils/wait_helper.py
```

Purpose:
- Dynamic explicit waits
- Smart synchronization
- Avoids hardcoded sleeps

---

### 4. Decision-Based Rerun Logic

Implemented using:

```text
pytest-rerunfailures
```

Pytest Configuration:

```ini
addopts = -v --tb=short --reruns 2
```

Purpose:
- Automatically refreshes tests on failure.
- Handles flaky execution
- Improves execution stability

---
# 3.4 MCP Implementation Layer

## Implemented MCP Components

---

### 1. LLM-Powered Test Data Generation

File:
```text
utils/llm_testdata_generator.py
```

Purpose:
- Dynamically generates test data
- Simulates AI-generated test inputs

---

### 2. LLM-Assisted Failure Analysis

File:
```text
utils/failure_analyzer.py
```

Purpose:
- Analyzes failure messages
- Suggests possible root causes

---

### 3. LLM Locator Suggestions

File:
```text
utils/locator_suggester.py
```

Purpose:
- Suggests improved locator strategies
- Helps optimize automation stability

---

# 3.5 Performance Engineering

## Implemented Features

- API Response Time Measurement
- Performance Validation
- Execution Timing
- Trend Logging

File:
```text
utils/performance_helper.py
```

---

# Run Performance Test

```bash
pytest tests/api/test_get_notes.py -v
```

---

# 3.6 Reporting

## Allure Report Generation

Run Tests:

```bash
pytest -v --alluredir=allure-results
```

Generate Report:

```bash
allure serve allure-results
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Activate Virtual Environment

## Windows

```bash
venv\Scripts\activate
```

---

# Complete Framework Features

- Hybrid UI + API Automation
- Parallel Execution
- Selenium Grid
- Docker Integration
- Jenkins CI/CD
- Agentic Automation
- MCP Concepts
- Performance Engineering
- Allure Reporting
- Distributed Execution
- Retry Logic
- Self-Healing Framework
- Intelligent Synchronization

---

# Final Deliverables

- Manual Test Plan
- Test Case Repository
- RTM
- Hybrid Automation Framework
- Jenkins Pipeline
- Selenium Grid Setup
- Allure Report
- Parallel Execution Suite
- MCP Utilities
- Agentic Automation Utilities

---