from kubernetes import client, config

def get_deployments():

    try:
        config.load_incluster_config()
    except:
        config.load_kube_config()

    apps = client.AppsV1Api()

    deployments = apps.list_deployment_for_all_namespaces()

    result = []

    for dep in deployments.items:
        result.append({
            "namespace": dep.metadata.namespace,
            "name": dep.metadata.name,
            "replicas": dep.spec.replicas
        })

    return result