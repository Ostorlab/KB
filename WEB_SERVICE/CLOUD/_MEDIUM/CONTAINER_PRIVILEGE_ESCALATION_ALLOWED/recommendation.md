Disable privilege escalation explicitly. Removing the setting is not enough, because Kubernetes allows privilege escalation when nothing is defined, and Docker does the same unless its daemon is configured otherwise:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: worker
	spec:
	  containers:
	    - name: worker
	      image: registry.example.com/worker:1.8.0
	      securityContext:
	        runAsNonRoot: true
	        runAsUser: 10001
	        allowPrivilegeEscalation: false
	        capabilities:
	          drop: ["ALL"]
	```

=== "Docker Compose"

	```yaml
	services:
	  worker:
	    image: registry.example.com/worker:1.8.0
	    user: "10001:10001"
	    cap_drop:
	      - ALL
	    security_opt:
	      - no-new-privileges:true
	```

- Kubernetes rejects `allowPrivilegeEscalation: false` on a container that is privileged or has the `SYS_ADMIN` capability. Remove these settings first.
- When the application uses `sudo` or another `setuid` program, change the image so that it runs directly with the right user.
- In Kubernetes, enforce the `restricted` Pod Security Standard on the namespace. It requires `allowPrivilegeEscalation: false` on every container.
