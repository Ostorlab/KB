`cluster-admin` is a built-in Kubernetes role that allows **every action on every resource**. When a `ClusterRoleBinding` grants it, the subject of the binding controls the whole cluster: it can read all the secrets, change or delete any workload, and create new permissions. When a `RoleBinding` grants it, the same power applies to everything inside one namespace.

The risk is highest when the role is given to a service account. By default, Kubernetes places the token of the service account inside every Pod that uses it. An attacker who gains code execution in one of these Pods can read the token and use it to call the Kubernetes API with the rights of `cluster-admin`.

The following manifest gives full control of the cluster to the service account of an application:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: ClusterRoleBinding
	metadata:
	  name: deployer-admin
	roleRef:
	  apiGroup: rbac.authorization.k8s.io
	  kind: ClusterRole
	  name: cluster-admin
	subjects:
	  - kind: ServiceAccount
	    name: deployer
	    namespace: ci
	```
