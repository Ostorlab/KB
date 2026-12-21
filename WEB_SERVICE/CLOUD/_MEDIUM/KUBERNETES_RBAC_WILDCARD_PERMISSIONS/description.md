A Kubernetes role lists the resources and the actions that it allows. When a rule uses the **wildcard `*`**, it allows all the resources, or all the actions, of its scope.

This creates two problems:

- The role gives access to sensitive objects that its user rarely needs. A wildcard on the resources includes the secrets, and a wildcard on the actions includes the ones that change or delete objects.
- The role grows by itself. When a new type of resource is installed in the cluster, the wildcard covers it immediately, and nobody reviews this new access.

An attacker who obtains the credentials of a workload with such a role, for example by reading the service account token inside a compromised Pod, can read secrets, start new Pods, and extend their access. When the same rule has a wildcard for the API groups, the resources and the actions, the role is close to `cluster-admin`.

The following role allows every action on every resource of the core API group and of the `apps` group:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: ClusterRole
	metadata:
	  name: operator
	rules:
	  - apiGroups: ["", "apps"]
	    resources: ["*"]
	    verbs: ["*"]
	```
