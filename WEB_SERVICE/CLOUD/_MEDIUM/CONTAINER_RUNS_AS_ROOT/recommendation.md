Run the container with a user that has no special rights:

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
	        runAsNonRoot: true
	        runAsUser: 10001
	        runAsGroup: 10001
	        allowPrivilegeEscalation: false
	```

=== "Docker Compose"

	```yaml
	services:
	  api:
	    image: registry.example.com/api:2.3.0
	    user: "10001:10001"
	    security_opt:
	      - no-new-privileges:true
	```

With `runAsNonRoot: true`, Kubernetes refuses to start a container that would run as `root`.

Create the user in the image as well, so that the application has access to the files it needs:

```dockerfile
FROM debian:13-slim
RUN groupadd --gid 10001 app && useradd --uid 10001 --gid app --no-create-home app
COPY --chown=app:app ./app /app
USER 10001:10001
CMD ["/app/server"]
```

- When the application listens on a port below 1024, make it listen on a higher port, such as 8080, and map the public port to it.
- When a volume belongs to `root`, set `fsGroup` in the security context of the Kubernetes Pod, or change the owner of the files once.
