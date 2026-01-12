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

# En Airflow, una Connection representa la configuración de acceso a un sistema externo.
# Contiene información como host, puerto, esquema, usuario, contraseña, tokens o claves
# adicionales, y se define y gestiona desde la interfaz de Airflow o mediante variables
# de entorno. La Connection no ejecuta ninguna lógica, solo almacena credenciales y
# parámetros de conexión de forma centralizada y segura.

# Un Hook es una abstracción de Airflow que encapsula la lógica necesaria para conectarse
# a un sistema externo utilizando una Connection. El Hook recupera la Connection
# correspondiente, inicializa el cliente adecuado (por ejemplo HTTP, base de datos, etc.)
# y expone métodos de alto nivel para interactuar con dicho sistema (peticiones HTTP,
# ejecución de consultas, envío de datos, etc.).

# La principal diferencia es que la Connection es pasiva (configuración),
# mientras que el Hook es activo (lógica de conexión y comunicación).
# Esta separación permite desacoplar credenciales del código, reutilizar conexiones
# entre diferentes DAGs y operadores, mejorar la seguridad y facilitar el mantenimiento
# y la observabilidad de los pipelines en Airflow.