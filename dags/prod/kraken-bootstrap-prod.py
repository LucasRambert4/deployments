from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='45 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:0e30bfb5134ab534831addc9a9db3df3b57d0336'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/lucasrambert4/kraken-bootstrap@sha256:8d54703bc2bba5d4fbdeca63724328d62b6d4d82e2d26b441cfea1202653d01c',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
