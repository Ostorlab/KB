Delete the binding, for example with `kubectl delete clusterrolebinding public-view`, then grant the role to a named identity. Use a service account for a workload, and a user or a group of your identity provider for a person:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: RoleBinding
	metadata:
	  name: dashboard-view
	  namespace: shop
	roleRef:
	  apiGroup: rbac.authorization.k8s.io
	  kind: ClusterRole
	  name: view
	subjects:
	  - kind: ServiceAccount
	    name: dashboard
	    namespace: monitoring
	```

- Do not replace `system:unauthenticated` with `system:authenticated`. That group contains every authenticated identity, and on some managed platforms this includes accounts from outside your organization.
- Check what an anonymous user can do with `kubectl auth can-i --list --as=system:anonymous --as-group=system:unauthenticated`. By default, Kubernetes allows only a few endpoints, such as the health and version information.
- When nothing in the cluster needs anonymous requests, disable them with the `--anonymous-auth=false` flag of the API server. Check first that your health checks do not depend on them.
- If the binding was active on a cluster that is reachable from the internet, review the audit logs of the API server for requests from `system:anonymous`, and rotate the secrets that the role could read.
