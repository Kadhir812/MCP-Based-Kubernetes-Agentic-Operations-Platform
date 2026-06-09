from kubernetes import client, config

def get_nodes():

    try:
        config.load_incluster_config()
    except:
        config.load_kube_config()

    v1 = client.CoreV1Api()

    nodes = v1.list_node()

    result = []

    for node in nodes.items:
        result.append({
            "name": node.metadata.name
        })

    return result