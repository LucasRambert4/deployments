from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-demo-python-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:e5dff84fbe46d02ecbd6a910b9cfd0120bf68002'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-efrei-groupe-1/kraken-demo-python@sha256:c65982c7b1f3168063f2755e322b93eeea3911dd5cf37b51f6f57c391d4c5472',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
