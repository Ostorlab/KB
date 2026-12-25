**Ask everyone for a login, leave the default role empty, and give each role to a group.** An account without a role can then log in, but it sees no application:

=== "Argo CD"

	```yaml
	apiVersion: v1
	kind: ConfigMap
	metadata:
	  name: argocd-cm
	  namespace: argocd
	data:
	  url: https://deployments.example.com
	  users.anonymous.enabled: "false"
	  oidc.config: |
	    name: Shop
	    issuer: https://login.example.com
	    clientID: argocd
	    clientSecret: $oidc.shop.clientSecret
	    requestedScopes: [openid, profile, email, groups]
	---
	apiVersion: v1
	kind: ConfigMap
	metadata:
	  name: argocd-rbac-cm
	  namespace: argocd
	data:
	  policy.default: ""
	  policy.csv: |
	    g, operations, role:admin
	    g, developers, role:readonly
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
	    defaultPolicy: ""
	    policy: |
	      g, operations, role:admin
	      g, developers, role:readonly
	```

- Remove `server.disable.auth` from the config map `argocd-cmd-params-cm`, and the option `--disable-auth` from the command of the server. When a proxy asks for the login before Argo CD, keep the login of Argo CD too, because the Pods of the cluster can go around the proxy.
- If visitors must see a few applications without a login, create a role with only these rights, such as `p, role:visitors, applications, get, website/*, allow`, and name it in `policy.default`. Do not use `role:readonly`, which also gives the logs of all the containers.
- Give a team a role for its own project only, such as `p, role:shop, applications, sync, shop/*, allow`.
- If the server was open, look at the history of the applications for changes that you do not recognize, and replace the credentials that the applications and the repositories use.
