**Ask for a login before the traffic reaches the tool.** The way to do it depends on the controller. These examples use the annotations of the NGINX controller, a policy of Envoy Gateway and a middleware of Traefik, each one with a secret that holds the users:

=== "Ingress"

	```yaml
	apiVersion: networking.k8s.io/v1
	kind: Ingress
	metadata:
	  name: prometheus
	  annotations:
	    nginx.ingress.kubernetes.io/auth-type: basic
	    nginx.ingress.kubernetes.io/auth-secret: prometheus-users
	    nginx.ingress.kubernetes.io/auth-realm: Prometheus
	spec:
	  ingressClassName: nginx
	  tls:
	    - hosts:
	        - metrics.example.com
	      secretName: metrics-certificate
	  rules:
	    - host: metrics.example.com
	      http:
	        paths:
	          - path: /
	            pathType: Prefix
	            backend:
	              service:
	                name: prometheus
	                port:
	                  number: 9090
	```

=== "Gateway API"

	```yaml
	apiVersion: gateway.networking.k8s.io/v1
	kind: HTTPRoute
	metadata:
	  name: prometheus
	spec:
	  parentRefs:
	    - name: shop
	  hostnames:
	    - metrics.example.com
	  rules:
	    - backendRefs:
	        - name: prometheus
	          port: 9090
	---
	apiVersion: gateway.envoyproxy.io/v1alpha1
	kind: SecurityPolicy
	metadata:
	  name: prometheus-login
	spec:
	  targetRefs:
	    - group: gateway.networking.k8s.io
	      kind: HTTPRoute
	      name: prometheus
	  basicAuth:
	    users:
	      name: prometheus-users
	```

=== "Traefik"

	```yaml
	apiVersion: traefik.io/v1alpha1
	kind: Middleware
	metadata:
	  name: dashboard-login
	spec:
	  basicAuth:
	    secret: dashboard-users
	---
	apiVersion: traefik.io/v1alpha1
	kind: IngressRoute
	metadata:
	  name: traefik-dashboard
	spec:
	  entryPoints:
	    - websecure
	  routes:
	    - match: Host(`traefik.example.com`)
	      kind: Rule
	      middlewares:
	        - name: dashboard-login
	      services:
	        - name: api@internal
	          kind: TraefikService
	```

- A single sign-on is better than a shared password. Use `nginx.ingress.kubernetes.io/auth-url` with a program such as `oauth2-proxy`, the setting `oidc` of a `SecurityPolicy`, or a `forwardAuth` middleware.
- Use HTTPS, because basic authentication sends the password with each request.
- Turn on the login of the tool itself when it has one: `--web.config.file` for Prometheus, Alertmanager and Pushgateway, `--app-name basic-auth` for MLflow, `QDRANT__SERVICE__API_KEY` for Qdrant, and `authorizationEnabled` for Milvus. It also protects the tool from the other workloads of the cluster.
- Never publish Flink. Its documentation says that a cluster must not be on the internet, because it runs all the code that it receives.
- When only the administrators need the tool, remove the ingress and use `kubectl port-forward` or a VPN.
- If the tool was public, look at the logs of the ingress controller for requests that you do not recognize, and replace the credentials that the tool could show.
