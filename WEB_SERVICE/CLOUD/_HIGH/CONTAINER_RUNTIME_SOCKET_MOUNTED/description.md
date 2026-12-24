The **socket of the container runtime**, such as `/var/run/docker.sock` for Docker or `/run/containerd/containerd.sock` for containerd, is the interface used to control all the containers of a host. The runtime usually runs as `root`, and access to its socket is not limited to a subset of operations.

When this socket is mounted in a container, any process that can open it can control the runtime. An attacker who gains code execution in the container can ask the runtime to start a new privileged container with the file system of the host mounted inside it. This gives them full control of the host, and of every other container that runs on it.

Mounting the socket as read-only does not prevent the attack. The read-only option protects the socket file itself, but requests can still be sent through it.

The following configurations expose the Docker socket to a container:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: builder
	spec:
	  containers:
	    - name: builder
	      image: registry.example.com/builder:2.1.0
	      volumeMounts:
	        - name: docker-socket
	          mountPath: /var/run/docker.sock
	  volumes:
	    - name: docker-socket
	      hostPath:
	        path: /var/run/docker.sock
	```

=== "Docker Compose"

	```yaml
	services:
	  builder:
	    image: registry.example.com/builder:2.1.0
	    volumes:
	      - /var/run/docker.sock:/var/run/docker.sock
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  volume {
	    name      = "docker"
	    host_path = "/var/run/docker.sock"
	  }

	  container_definitions = jsonencode([
	    {
	      name   = "agent"
	      image  = "registry.example.com/agent:5.2.0"
	      memory = 256
	      mountPoints = [
	        { sourceVolume = "docker", containerPath = "/var/run/docker.sock" }
	      ]
	    }
	  ])
	}
	```
