# Developing a Data Management Package Set Final Project

## Overview
This project is a data management pipeline built using Python and Apache Airflow. It performs these steps:
1. **Sanitization** – Cleans initial data by getting rid of whitespace and absent values.
2. **Obfuscation** – Anonymizes sensitive information like names and emails.
3. **Minimization** – Reducing and storing only the necessary amount of sensitive information based on predefined parameters.

## Applications Used
- Python
- Apache Airflow
- Docker
- PostgreSQL
- pandas

## How to Run
1. Start Airflow using Docker.
2. Open `localhost:8080` in your browser.
3. Trigger the DAG named `data_management_pipeline`.

## Author
Zaynab Islam