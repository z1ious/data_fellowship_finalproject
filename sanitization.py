def sanitize_data(record):
    sanitized = {}
    for key, value in record.items():
        if isinstance(value, str):
            sanitized[key] = value.strip()
        elif value is None:
            sanitized[key] = "N/A"
        else:
            sanitized[key] = value
    return sanitized


if __name__ == "__main__":
    sample = {"name": "  Alice  ", "email": None, "age": 30}
    print(sanitize_data(sample))


from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from sanitization import sanitize_data

def run_sanitization():
    sample = {"name": "  Alice  ", "email": None, "age": 30}
    cleaned = sanitize_data(sample)
    print("Sanitized:", cleaned)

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

    sanitize_task