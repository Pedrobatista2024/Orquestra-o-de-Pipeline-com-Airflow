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
    dag_id='etl_silver_transform',
    default_args=default_args,
    description='Transformação dos dados da camada RAW para SILVER com Data Quality',
    schedule='18 10 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=local_tz),
    catchup=False,
    template_searchpath='/usr/local/airflow/', 
    max_active_runs=1,
    tags=['silver', 'transform', 'data_quality']
) as dag:

    create_silver_tables = SQLExecuteQueryOperator(
        task_id='create_silver_tables',
        conn_id='sqlite_db',
        sql='include/scripts/02_create_silver_tables.sql',
        split_statements=True
    )

    transform_u = SQLExecuteQueryOperator(
        task_id='transform_usuarios',
        conn_id='sqlite_db',
        sql='include/scripts/transformations/raw_to_silver_usuarios.sql',
        split_statements=True
    )

    transform_p = SQLExecuteQueryOperator(
        task_id='transform_posts',
        conn_id='sqlite_db',
        sql='include/scripts/transformations/raw_to_silver_posts.sql',
        split_statements=True
    )

    dq_volumetria = SQLExecuteQueryOperator(
        task_id='dq_check_volumetria',
        conn_id='sqlite_db',
        sql='include/scripts/data_quality/check_contagem_registros.sql',
    )

    dq_duplicados = SQLExecuteQueryOperator(
        task_id='dq_check_posts_duplicados',
        conn_id='sqlite_db',
        sql='include/scripts/data_quality/check_posts_duplicados.sql',
    )

    dq_emails = SQLExecuteQueryOperator(
        task_id='dq_check_emails',
        conn_id='sqlite_db',
        sql='include/scripts/data_quality/check_usuarios_email.sql',
    )

    create_silver_tables >> [transform_u, transform_p]
    
    transform_u >> [dq_volumetria, dq_emails]
    transform_p >> dq_duplicados