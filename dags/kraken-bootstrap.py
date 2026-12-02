from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:bfa339a19461c4b83e1cc7b81e0872fe6bd298ac'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/lucasrambert4/kraken-bootstrap:bfa339a19461c4b83e1cc7b81e0872fe6bd298ac',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
