When the Kubernetes API server receives a request without credentials, it can treat it as an **anonymous request**. The request then gets the user name `system:anonymous` and the group `system:unauthenticated`. Anonymous requests are enabled by default with the usual authorization modes, and they are safe only because these two identities have almost no permissions.

A `RoleBinding` or a `ClusterRoleBinding` that names one of them removes this protection. Anyone who can reach the API server can then use the granted role without a password, a token or a certificate. Depending on the role, an attacker can read secrets, start their own containers, or take control of the cluster. The API server of a managed cluster is often reachable from the internet, so the attack may not require any prior access to the network.

The following manifest lets anyone read all the resources covered by the `view` role, in every namespace:

=== "Kubernetes"

	```yaml
	apiVersion: rbac.authorization.k8s.io/v1
	kind: ClusterRoleBinding
	metadata:
	  name: public-view
	roleRef:
	  apiGroup: rbac.authorization.k8s.io
	  kind: ClusterRole
	  name: view
	subjects:
	  - apiGroup: rbac.authorization.k8s.io
	    kind: Group
	    name: system:unauthenticated
	```
