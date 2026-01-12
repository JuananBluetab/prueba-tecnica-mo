from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator   # DummyOperator desfasado
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(1900, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(seconds=5)
}

with DAG(
    dag_id='test',
    default_args=default_args,
    schedule='0 3 * * *',  # Diario a las 03:00 UTC
    catchup=False,
    tags=['prueba_tecnica'],
    dagrun_timeout=timedelta(minutes=10) 
) as dag:

    start = EmptyOperator(task_id="start")
    end = EmptyOperator(task_id="end")

    start >> end