Remove these settings. The default profiles of the runtime work for almost every application:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: builder
	spec:
	  securityContext:
	    seccompProfile:
	      type: RuntimeDefault
	  containers:
	    - name: builder
	      image: registry.example.com/builder:2.1.0
	      securityContext:
	        allowPrivilegeEscalation: false
	        appArmorProfile:
	          type: RuntimeDefault
	```

=== "Docker Compose"

	```yaml
	services:
	  builder:
	    image: registry.example.com/builder:2.1.0
	    security_opt:
	      - no-new-privileges:true
	```

- When the application needs a system call that the default profile blocks, write a profile that adds only this call. Use `type: Localhost` in Kubernetes, or `seccomp:./profile.json` in Docker Compose.
- These settings are often added for tools that build images inside a container. Prefer a tool that works without them, such as a rootless BuildKit with user namespaces, and run it on dedicated nodes.
- In Kubernetes, enforce the `baseline` Pod Security Standard on the namespaces. It rejects these settings.
