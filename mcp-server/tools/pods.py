from kubernetes import client, config


def get_k8s_client():
    """
    Load Kubernetes configuration.
    Uses local kubeconfig when running locally.
    Uses in-cluster config when running inside Kubernetes.
    """
    try:
        config.load_incluster_config()
    except Exception:
        config.load_kube_config()

    return client.CoreV1Api()


def get_pods():
    """
    Return all pods across all namespaces.
    """
    try:
        v1 = get_k8s_client()
    except Exception as exc:
        return {"error": f"Unable to load Kubernetes configuration: {exc}"}

    pods = v1.list_pod_for_all_namespaces()

    result = []

    for pod in pods.items:
        result.append(
            {
                "namespace": pod.metadata.namespace,
                "name": pod.metadata.name,
                "status": pod.status.phase,
                "node": pod.spec.node_name,
                "pod_ip": pod.status.pod_ip
            }
        )

    return result