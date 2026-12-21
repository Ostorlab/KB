On Linux, a process can start a program that has **more privileges than itself**. This happens with programs that have the `setuid` bit, such as `su` or `sudo`, and with programs that have file capabilities. The kernel offers a flag, `no_new_privs`, that turns this behavior off for a process and all its children.

The configuration of this container explicitly leaves the flag off. An attacker who gains code execution as a normal user can then use a vulnerable or badly configured `setuid` program in the image to become `root` inside the container. This makes the next steps of an attack easier, such as changing the application or trying to escape to the host.

The following configurations allow privilege escalation:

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
	        runAsUser: 10001
	        allowPrivilegeEscalation: true
	```

=== "Docker Compose"

	```yaml
	services:
	  worker:
	    image: registry.example.com/worker:1.8.0
	    user: "10001:10001"
	    security_opt:
	      - no-new-privileges:false
	```
