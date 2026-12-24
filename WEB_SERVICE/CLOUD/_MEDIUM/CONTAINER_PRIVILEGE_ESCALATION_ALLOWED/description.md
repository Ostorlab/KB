The processes of this container can get **more privileges than they started with**. An attacker who gains code execution as a normal user can use a vulnerable or badly configured program of the image to become `root` inside the container. This makes the next steps of an attack easier, such as changing the application or trying to escape to the host.

On Linux, a program with the `setuid` bit, such as `su` or `sudo`, runs with the privileges of its owner, and a program with file capabilities gets these capabilities. The flag `no_new_privs` of the kernel turns this behavior off for a process and all its children. The configuration of this container explicitly leaves the flag off.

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
