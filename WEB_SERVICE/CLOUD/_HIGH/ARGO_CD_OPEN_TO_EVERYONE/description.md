Argo CD deploys the applications of a Kubernetes cluster from Git repositories. By default, it has the rights of a cluster administrator. This configuration **gives the rights of Argo CD to everyone who can reach it, or to every account**. One of these settings does it:

- `server.disable.auth: "true"`, or the option `--disable-auth`, turns the login off. Every visitor is an administrator.
- `users.anonymous.enabled: "true"` lets the visitors in without a login and gives them the role of `policy.default`. When the operator of Argo CD manages the server, this role is `role:readonly`, unless the configuration names another one.
- `policy.default: role:admin` makes each account that can log in an administrator, for example each person of the company. The list of administrators in `policy.csv` has no effect then, because no rule can take a right of the default role away.

An administrator of Argo CD can deploy any object to the clusters. An attacker can use it to:

- Start a privileged Pod and take control of the nodes and of the whole cluster.
- Change the repository or the image of an application, so that production runs the code of the attacker.
- Read the credentials that the applications use.

With `role:readonly`, an attacker cannot change anything, but reads the objects of all the applications, the logs of their containers, and the addresses of the clusters and of the repositories.

Every Pod of the cluster can connect to the server of Argo CD, because its own network policy allows it. So one compromised application is enough, even when the server is not on the internet.

The following configurations give the role of the administrators to everyone:

=== "Argo CD"

	```yaml
	apiVersion: v1
	kind: ConfigMap
	metadata:
	  name: argocd-cm
	  namespace: argocd
	data:
	  url: https://deployments.example.com
	  users.anonymous.enabled: "true"
	---
	apiVersion: v1
	kind: ConfigMap
	metadata:
	  name: argocd-rbac-cm
	  namespace: argocd
	data:
	  policy.default: role:admin
	```

=== "Argo CD operator"

	```yaml
	apiVersion: argoproj.io/v1beta1
	kind: ArgoCD
	metadata:
	  name: argocd
	  namespace: argocd
	spec:
	  sso:
	    provider: dex
	    dex:
	      openShiftOAuth: true
	  rbac:
	    defaultPolicy: role:admin
	    policy: |
	      g, operations, role:admin
	```
