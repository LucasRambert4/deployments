from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:1d3d150c891adf6c86ffa7c456e241b9b98fdfa3'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/lucasrambert4/kraken-bootstrap@sha256:c31fb7bffe2dfc61200d16ae1e56e9de40a750ee05490daf2bdca081b5c2d41d',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
