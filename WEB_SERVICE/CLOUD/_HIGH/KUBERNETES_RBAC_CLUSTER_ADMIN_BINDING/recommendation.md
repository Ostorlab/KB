Replace `cluster-admin` with a role that lists only the actions the subject needs. Use a `Role` and a `RoleBinding` when the access can stay inside one namespace:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: Role
	metadata:
	  name: deployer
	  namespace: shop
	rules:
	  - apiGroups: ["apps"]
	    resources: ["deployments"]
	    verbs: ["get", "list", "create", "update", "patch"]
	---
	apiVersion: rbac.authorization.k8s.io/v1
	kind: RoleBinding
	metadata:
	  name: deployer
	  namespace: shop
	roleRef:
	  apiGroup: rbac.authorization.k8s.io
	  kind: Role
	  name: deployer
	subjects:
	  - kind: ServiceAccount
	    name: deployer
	    namespace: ci
	```

- The `roleRef` of an existing binding cannot be changed. Delete the old binding with `kubectl delete clusterrolebinding deployer-admin`, then create the new one.
- Take the list of actions from what the workload really does. The example includes `create` because this service account also deploys new applications.
- Check the result with `kubectl auth can-i --list --as=system:serviceaccount:ci:deployer -n shop`.
- Set `automountServiceAccountToken: false` on the Pods that do not call the Kubernetes API.
- Keep `cluster-admin` for a small number of administrators, and use it only when a task requires it.
