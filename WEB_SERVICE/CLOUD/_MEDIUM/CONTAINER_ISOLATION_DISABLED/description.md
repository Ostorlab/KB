All the containers of a machine share its kernel. The container runtime adds several protections between a container and this kernel, and they are active by default. Here, the configuration **turns one of them off**:

- **seccomp** blocks the system calls that a normal application does not use. Without it, the container can call every one of them, and many vulnerabilities of the kernel become usable.
- **AppArmor** and **SELinux** limit the files and the operations of the container. Without them, a process that leaves the container meets no other barrier.
- The runtime hides sensitive parts of `/proc` and `/sys`, such as the memory of the kernel. An unmasked `/proc` shows them, and lets the container change settings of the host.

This is not a vulnerability by itself. But an attacker who gains code execution in the container can use the missing protection to escape to the host, and then reach the other containers.

The following configurations turn protections off:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: builder
	spec:
	  securityContext:
	    seccompProfile:
	      type: Unconfined
	  containers:
	    - name: builder
	      image: registry.example.com/builder:2.1.0
	      securityContext:
	        procMount: Unmasked
	        appArmorProfile:
	          type: Unconfined
	```

=== "Docker Compose"

	```yaml
	services:
	  builder:
	    image: registry.example.com/builder:2.1.0
	    security_opt:
	      - seccomp:unconfined
	      - apparmor:unconfined
	```
