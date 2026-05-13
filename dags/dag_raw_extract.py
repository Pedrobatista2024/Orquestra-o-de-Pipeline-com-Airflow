from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from datetime import datetime, timedelta
import pendulum
import pandas as pd
from sqlalchemy import create_engine
from include.src.extract_api import extract_usuarios, extract_posts
local_tz = pendulum.timezone("America/Fortaleza")

default_args = {
    'owner': 'Pedro Batista',
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    dag_id='etl_raw_extract',
    default_args=default_args,
    schedule='16 10 * * *',
    start_date=datetime(2026, 1, 1, tzinfo=local_tz),
    catchup=False,
    template_searchpath='/usr/local/airflow/',
    max_active_runs=1,
    tags=['raw', 'extract', 'api']
) as dag:

    create_raw_tables = SQLExecuteQueryOperator(
        task_id='create_raw_tables',
        conn_id='sqlite_db',
        sql='include/scripts/01_create_raw_tables.sql',
        split_statements=True,
    )

    def save_to_sqlite(df, table_name):
        engine = create_engine('sqlite:////usr/local/airflow/include/dados_negocio.db')
        df.to_sql(table_name, con=engine, if_exists='replace', index=False)
        print(f"Sucesso: {len(df)} registros salvos na tabela {table_name}.")

    
    def task_extract_u():
        df = extract_usuarios()
        save_to_sqlite(df, 'raw_usuarios')

    extract_u = PythonOperator(
        task_id='extract_usuarios_to_db',
        python_callable=task_extract_u
    )

    
    def task_extract_p():
        df = extract_posts()
        save_to_sqlite(df, 'raw_posts')

    extract_p = PythonOperator(
        task_id='extract_posts_to_db',
        python_callable=task_extract_p
    )

    create_raw_tables >> [extract_u, extract_p]