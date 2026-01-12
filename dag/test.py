from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator   # DummyOperator desfasado
from airflow.models import BaseOperator
from datetime import datetime, timedelta
from airflow.sdk import TaskGroup

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(1900, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(seconds=5)
}

class TimeDiff(BaseOperator):
    def __init__(self, diff_date: str, *args, **kwargs):
        """
        diff_date: fecha en formato 'YYYY-MM-DD HH:MM:SS' o 'YYYY-MM-DD'
        """
        super().__init__(*args, **kwargs)
        self.diff_date = diff_date

    def execute(self, context):
        fecha_obj = datetime.fromisoformat(self.diff_date)
        ahora = datetime.utcnow()
        diferencia = ahora - fecha_obj
        print(f"Diferencia entre {ahora} y {fecha_obj}: {diferencia}")
        return diferencia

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

    tiempo = TimeDiff(
        task_id='diferencia_tiempo',
        diff_date='2025-01-01 00:00:00'
    )