from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from sanitization import sanitize_data
from obfuscation import obfuscate_data
from minimization import minimize_data

def run_sanitization():
    sample = {"name": "  Alice  ", "email": None, "age": 30}
    cleaned = sanitize_data(sample)
    print("Sanitized:", cleaned)
    return cleaned

def run_obfuscation():
    sample = {"name": "Alice", "email": "alice@example.com", "age": 30}
    obfuscated = obfuscate_data(sample)
    print("Obfuscated:", obfuscated)

def run_minimization():
    sample = {"name": "Alice", "email": "alice@example.com", "age": 30}
    minimized = minimize_data(sample)
    print("Minimized:", minimized)

with DAG(
    dag_id="data_management_pipeline",
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    sanitize_task = PythonOperator(
        task_id="sanitize_data",
        python_callable=run_sanitization
    )

    obfuscate_task = PythonOperator(
        task_id="obfuscate_data",
        python_callable=run_obfuscation
    )

    minimization_task = PythonOperator(
        task_id="minimize_data",
        python_callable=run_minimization
    )

    sanitize_task >> obfuscate_task >> minimization_task
