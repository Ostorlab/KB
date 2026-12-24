Remove the permission, or limit it to what the workload uses. Give access to the secrets of one namespace, and only to the ones with a known name:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: ClusterRole
	metadata:
	  name: monitoring
	rules:
	  - apiGroups: [""]
	    resources: ["pods"]
	    verbs: ["get", "list", "watch"]
	---
	apiVersion: rbac.authorization.k8s.io/v1
	kind: Role
	metadata:
	  name: monitoring-credentials
	  namespace: monitoring
	rules:
	  - apiGroups: [""]
	    resources: ["secrets"]
	    resourceNames: ["monitoring-credentials"]
	    verbs: ["get"]
	```

=== "Terraform"

	```hcl
	resource "kubernetes_cluster_role_v1" "monitoring" {
	  metadata {
	    name = "monitoring"
	  }

	  rule {
	    api_groups = [""]
	    resources  = ["pods"]
	    verbs      = ["get", "list", "watch"]
	  }
	}

	resource "kubernetes_role_v1" "monitoring_credentials" {
	  metadata {
	    name      = "monitoring-credentials"
	    namespace = "monitoring"
	  }

	  rule {
	    api_groups     = [""]
	    resources      = ["secrets"]
	    resource_names = ["monitoring-credentials"]
	    verbs          = ["get"]
	  }
	}
	```

- Do not give `list` or `watch` on secrets. Their answers contain the values of the secrets, and not only their names.
- When the role belongs to a tool that you install, such as an ingress controller, look for an option that limits it to some namespaces.
- Some operators need one of these permissions to work. Keep them in their own namespace, limit who can start Pods there, and treat them as part of the control plane.
- To see what a service account can do, use `kubectl auth can-i --list --as=system:serviceaccount:<namespace>:<name>`.
