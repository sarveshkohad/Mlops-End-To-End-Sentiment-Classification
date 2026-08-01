import os
import mlflow
from dotenv import load_dotenv
load_dotenv()

def promote_model():
    # Setting up remote tracking server

    dagshub_token = os.getenv("DAGSHUB_TOKEN")
    if not dagshub_token:
        raise EnvironmentError("DAGSHUB TOKEN not found")

    os.environ['MLFLOW_TRACKING_USERNAME'] = dagshub_token
    os.environ['MLFLOW_TRACKING_PASSWORD'] = dagshub_token

    dagshub_url = "https://dagshub.com"
    repo_owner = "sarveshkohad"
    repo_name = "Mlops-End-To-End-Sentiment-Classification"

    mlflow.set_tracking_uri(f"{dagshub_url}/{repo_owner}/{repo_name}.mlflow")

    client = mlflow.MlflowClient()

    model_name = "my_model"

    # Get the lastest version in staging
    latest_staging_version = client.get_latest_versions(model_name, stages=['Staging'])[0].version

    # Archieve the current production model
    prod_version = client.get_latest_versions(model_name, stages=['Production'])

    for version in prod_version:
        client.transition_model_version_stage(
            model_name,
            version=version.version,
            stage='Archieved'
        )

    client.transition_model_version_stage(
        name = model_name,
        version = latest_staging_version,
        stage='Production'
    )
    print(f"Model version {latest_staging_version} promoted to Production.")

if __name__ == "__main__":
    promote_model()