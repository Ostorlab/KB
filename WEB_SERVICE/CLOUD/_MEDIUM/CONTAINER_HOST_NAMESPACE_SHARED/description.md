Linux **namespaces** give each container its own view of the system. A container that shares a namespace with the host loses this separation for one part of the system:

- **Network**: the container uses the network interfaces of the host. It can reach services that listen only on `localhost` of the host and were never meant to be exposed, and it can listen on the ports of the host. In Kubernetes, network policies often do not apply to these Pods.
- **Process**: the container sees all the processes of the host and of the other containers. Their command lines can contain secrets, and with enough privileges an attacker can also read their environment variables and files, or stop them.
- **IPC**: the container can access the shared memory of the processes of the host, and read or change the data that they exchange.

The following configurations share the namespaces of the host with a container:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: metrics
	spec:
	  hostNetwork: true
	  hostPID: true
	  hostIPC: true
	  containers:
	    - name: metrics
	      image: registry.example.com/metrics:0.9.4
	```

=== "Docker Compose"

	```yaml
	services:
	  metrics:
	    image: registry.example.com/metrics:0.9.4
	    network_mode: host
	    pid: host
	    ipc: host
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  network_mode = "host"
	  pid_mode     = "host"

	  container_definitions = jsonencode([
	    {
	      name   = "agent"
	      image  = "registry.example.com/agent:5.2.0"
	      memory = 256
	    }
	  ])
	}
	```
