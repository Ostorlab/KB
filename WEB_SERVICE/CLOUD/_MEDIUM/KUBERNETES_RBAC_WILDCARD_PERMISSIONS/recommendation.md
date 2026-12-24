Replace each wildcard with the list of the resources and actions that the workload uses:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: Role
	metadata:
	  name: operator
	  namespace: shop
	rules:
	  - apiGroups: [""]
	    resources: ["configmaps"]
	    verbs: ["get", "list", "watch"]
	  - apiGroups: ["apps"]
	    resources: ["deployments"]
	    verbs: ["get", "list", "watch", "update", "patch"]
	```

- Use a `Role` instead of a `ClusterRole` when the access can stay inside one namespace.
- When the workload needs a few known objects, add `resourceNames` to the rule to limit the access to these objects. It has no effect on `create` and `deletecollection`: put these actions in another rule. For `list` and `watch`, the client must also select the object, as in `kubectl get configmaps --field-selector=metadata.name=my-configmap`.
- To find the actions that a workload uses, look at the requests of its service account in the audit logs of the API server.
- Give special attention to `secrets`, to the creation of Pods, and to the `bind`, `escalate` and `impersonate` actions. Each of them can be used to obtain more permissions.
