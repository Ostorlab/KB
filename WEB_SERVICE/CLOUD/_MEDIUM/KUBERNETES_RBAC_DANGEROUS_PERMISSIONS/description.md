Some permissions of Kubernetes give much more than their name says. Whoever has one of them can use it to **obtain other permissions**, often up to the control of the cluster:

- Reading the `secrets` of every namespace gives all the passwords, the certificates and the tokens of the cluster.
- `create` on `pods/exec` or `pods/attach` gives a shell in other containers, with their service account and their data. Access to `nodes/proxy` gives the same through the nodes, and leaves no trace in the audit log of the API server.
- `create` on `serviceaccounts/token` gives a valid token for a stronger service account.
- `impersonate` lets the caller act as another user or group.
- `bind` and `escalate` on roles let the caller give themselves any permission.
- The approval of certificate requests lets the caller obtain a certificate that identifies another user.
- Changing the admission webhooks lets the caller read and modify every object that is created, the secrets included.

The usual risk is a compromised workload. An attacker who runs code in a Pod with such a role uses its service account token to continue their attack.

The following role lets a monitoring tool read every secret of the cluster and open a shell in any container:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: ClusterRole
	metadata:
	  name: monitoring
	rules:
	  - apiGroups: [""]
	    resources: ["pods", "secrets"]
	    verbs: ["get", "list", "watch"]
	  - apiGroups: [""]
	    resources: ["pods/exec"]
	    verbs: ["create"]
	```

=== "Terraform"

	```hcl
	resource "kubernetes_cluster_role_v1" "monitoring" {
	  metadata {
	    name = "monitoring"
	  }

	  rule {
	    api_groups = [""]
	    resources  = ["pods", "secrets"]
	    verbs      = ["get", "list", "watch"]
	  }
	}
	```
