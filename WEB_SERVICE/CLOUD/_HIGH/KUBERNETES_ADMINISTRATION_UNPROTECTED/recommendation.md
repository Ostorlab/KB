Turn the checks on again. These are the values that the installation tools use by default:

=== "Kubelet"

	```yaml
	apiVersion: kubelet.config.k8s.io/v1beta1
	kind: KubeletConfiguration
	authentication:
	  anonymous:
	    enabled: false
	  webhook:
	    enabled: true
	  x509:
	    clientCAFile: /etc/kubernetes/pki/ca.crt
	authorization:
	  mode: Webhook
	readOnlyPort: 0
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
	        - --authorization-mode=Node,RBAC
	        - --client-ca-file=/etc/kubernetes/pki/ca.crt
	```

=== "Terraform (GKE)"

	```hcl
	resource "google_container_node_pool" "shop" {
	  name    = "shop"
	  cluster = google_container_cluster.shop.id

	  node_config {
	    kubelet_config {
	      cpu_manager_policy                     = "none"
	      insecure_kubelet_readonly_port_enabled = "FALSE"
	    }
	  }
	}
	```

- For `etcd`, set `--client-cert-auth=true` and `--peer-client-cert-auth=true` with a certificate authority that only `etcd` and the API server use.
- For people and pipelines, replace the static files of tokens and passwords with an OpenID Connect provider or with short-lived tokens of service accounts.
- For the dashboard, remove `--enable-skip-login`, and give its service account no permission.
- Move from Helm 2 to a current version of Helm, which has no server, then delete the Tiller deployment and its service.
- Limit the network access to the ports of the control plane and of the kubelet to the nodes and the administrators.
- If the service was reachable from outside the cluster, consider that the cluster is compromised: check its workloads, and replace its secrets and certificates.
