A Kubernetes cluster is controlled by a few services: the API server, the kubelet of each node, the `etcd` database and, in some clusters, the dashboard or Tiller. An option in this configuration **turns off a check that these services do on their callers**.

Whoever can reach the service on the network can then use it without the right credentials. This includes every compromised container, because most clusters let the Pods connect to these services. Depending on the option:

- `--authorization-mode=AlwaysAllow` lets every authenticated caller do everything.
- `--anonymous-auth=true` on the kubelet lets anyone run commands in the containers of the node.
- `--read-only-port` on the kubelet gives the list of the Pods and their settings without authentication.
- `--insecure-port` and `--insecure-bind-address` open an API server without authentication.
- `--basic-auth-file` and `--token-auth-file` keep permanent passwords and tokens in a plain text file.
- `--client-cert-auth=false` or `--auto-tls=true` on `etcd` accepts clients without a trusted certificate. `etcd` holds all the objects of the cluster, the secrets included.
- `--enable-skip-login` lets anyone use the dashboard with its own service account.
- Tiller, the server of Helm 2, obeys every caller of the cluster, often as `cluster-admin`.

The following examples turn off the access control of the kubelet and of the API server:

=== "Kubelet"

	```yaml
	apiVersion: kubelet.config.k8s.io/v1beta1
	kind: KubeletConfiguration
	authentication:
	  anonymous:
	    enabled: true
	authorization:
	  mode: AlwaysAllow
	readOnlyPort: 10255
	```

=== "API server"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: kube-apiserver
	  namespace: kube-system
	spec:
	  containers:
	    - name: kube-apiserver
	      image: registry.k8s.io/kube-apiserver:v1.34.0
	      command:
	        - kube-apiserver
	        - --authorization-mode=AlwaysAllow
	        - --token-auth-file=/etc/kubernetes/tokens.csv
	```

=== "Terraform (GKE)"

	```hcl
	resource "google_container_node_pool" "shop" {
	  name    = "shop"
	  cluster = google_container_cluster.shop.id

	  node_config {
	    kubelet_config {
	      cpu_manager_policy                     = "none"
	      insecure_kubelet_readonly_port_enabled = "TRUE"
	    }
	  }
	}
	```
