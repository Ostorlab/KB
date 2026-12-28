An ingress or a route gives a service of the cluster to clients outside of it. Here, it gives them **an administration or monitoring tool that asks for no login**, and it does not ask for one either.

Everyone who reaches the ingress controller can use the tool as an administrator does. Many controllers, such as NGINX and Traefik, get a public address in the cloud by default, so this is often the whole internet. On a private network, it is every person and every compromised machine of this network. Attackers find such tools quickly: when a public authority signs a certificate, the name of the host appears in public logs.

What an attacker gets depends on the tool:

- **Flink** and **Zeppelin** run the code that their clients send. The attacker can run commands in the cluster.
- **MLflow** lets everyone read, change and delete the models and the experiments.
- **Qdrant** and **Milvus** let everyone read, change and delete all the data.
- **Prometheus** gives all its metrics. Its path `/api/v1/targets` also lists the address of each server that it watches.
- **Alertmanager** lets everyone silence the alerts, for example before an attack.
- **The dashboard of Traefik** gives the whole configuration of the routes, with the names of the internal services.

The following examples publish Prometheus and the dashboard of Traefik without a login:

=== "Ingress"

	```yaml
	apiVersion: networking.k8s.io/v1
	kind: Ingress
	metadata:
	  name: prometheus
	spec:
	  ingressClassName: nginx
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
	---
	apiVersion: v1
	kind: Service
	metadata:
	  name: prometheus
	spec:
	  selector:
	    app: prometheus
	  ports:
	    - port: 9090
	---
	apiVersion: apps/v1
	kind: Deployment
	metadata:
	  name: prometheus
	spec:
	  selector:
	    matchLabels:
	      app: prometheus
	  template:
	    metadata:
	      labels:
	        app: prometheus
	    spec:
	      containers:
	        - name: prometheus
	          image: prom/prometheus:v3.8.1
	          ports:
	            - containerPort: 9090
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
	apiVersion: v1
	kind: Service
	metadata:
	  name: prometheus
	spec:
	  selector:
	    app: prometheus
	  ports:
	    - port: 9090
	---
	apiVersion: apps/v1
	kind: Deployment
	metadata:
	  name: prometheus
	spec:
	  selector:
	    matchLabels:
	      app: prometheus
	  template:
	    metadata:
	      labels:
	        app: prometheus
	    spec:
	      containers:
	        - name: prometheus
	          image: prom/prometheus:v3.8.1
	          ports:
	            - containerPort: 9090
	```

=== "Traefik"

	```yaml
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
	      services:
	        - name: api@internal
	          kind: TraefikService
	```
