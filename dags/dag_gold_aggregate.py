from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from datetime import datetime, timedelta
import pendulum
local_tz = pendulum.timezone("America/Fortaleza")

default_args = {
    'owner': 'Pedro Batista',
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    dag_id='etl_gold_aggregate',
    default_args=default_args,
    description='Camada de Analytics: Agregação de métricas para usuários',
    schedule='20 10 * * *',           
    start_date=datetime(2026, 1, 1, tzinfo=local_tz),
    catchup=False,
    template_searchpath='/usr/local/airflow/', 
    max_active_runs=1,
    tags=['gold', 'aggregate', 'analytics', 'pedro_batista']
) as dag:

    
    create_gold_tables = SQLExecuteQueryOperator(
        task_id='create_gold_tables',
        conn_id='sqlite_db',
        sql='include/scripts/03_create_gold_tables.sql',
        split_statements=True
    )

    
    aggregate_metrics = SQLExecuteQueryOperator(
        task_id='create_metricas_usuario',
        conn_id='sqlite_db',
        sql='include/scripts/transformations/silver_to_gold_metricas.sql',
        split_statements=True
    )

    
    create_gold_tables >> aggregate_metrics
