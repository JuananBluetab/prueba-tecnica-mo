from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator   # DummyOperator desfasado
from datetime import datetime, timedelta
from airflow.sdk import TaskGroup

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

    N = 6  # número de tareas dummy

    with TaskGroup('tasks_n') as tareas_n:
        task_n=[EmptyOperator(task_id=f'task_{i}') for i in range(1, N+1)]
        for i in range(0, N, 2):        # Impares
            for j in range(1, N, 2):    # Pares
                task_n[i] >> task_n[j]