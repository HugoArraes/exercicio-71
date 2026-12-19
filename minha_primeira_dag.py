from airflow.sdk import dag, task


@dag(dag_id="exercicio-7.1-HUGO-GALVAO-RIBEIRO-ARRAES", schedule=None, catchup=False)
def minha_dag():
    @task
    def apresentar(nome):
        print(f"Olá! Meu nome é {nome}.")

    apresentar("{{ dag_run.conf['nome'] }}")


minha_dag()
