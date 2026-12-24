The configuration makes the process of the container run as the **`root` user** (user ID `0`).

Unless user namespaces are used, `root` inside the container is the same user as `root` on the host. The container is still limited by its capabilities and its namespaces, but this user makes an attack easier in two ways:

- Inside the container, an attacker who exploits the application can change any file, install tools, and replace the application itself.
- If the attacker finds a way out of the container, through a kernel vulnerability or a mounted directory of the host, they arrive on the host as `root`.

The following configurations run a container as `root`, even when its image defines another user:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: api
	spec:
	  containers:
	    - name: api
	      image: registry.example.com/api:2.3.0
	      securityContext:
	        runAsUser: 0
	```

=== "Docker Compose"

	```yaml
	services:
	  api:
	    image: registry.example.com/api:2.3.0
	    user: root
	```
