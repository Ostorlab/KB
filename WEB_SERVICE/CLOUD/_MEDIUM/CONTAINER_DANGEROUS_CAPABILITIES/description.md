Linux divides the power of the `root` user into smaller units called **capabilities**. Container runtimes give a small default set to each container, and extra ones can be added in the configuration. Some of them are strong enough to weaken or break the isolation of the container:

- `SYS_ADMIN` allows a very large group of administration operations, including mounting file systems. It is a common way to escape from a container.
- `SYS_PTRACE` allows a process to inspect and change other processes. Combined with the process namespace of the host, it gives access to the processes of the host.
- `SYS_MODULE` allows loading code into the kernel, which is shared with the host.
- `NET_ADMIN` allows changing the network configuration, such as the routes and the firewall rules.
- `ALL` grants every capability, including all of the above.

An attacker who gains code execution in the container can use these capabilities to attack the host, the other containers, or the network.

The following configurations add dangerous capabilities to a container:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: agent
	spec:
	  containers:
	    - name: agent
	      image: registry.example.com/agent:5.2.0
	      securityContext:
	        capabilities:
	          add: ["SYS_ADMIN", "NET_ADMIN"]
	```

=== "Docker Compose"

	```yaml
	services:
	  agent:
	    image: registry.example.com/agent:5.2.0
	    cap_add:
	      - SYS_ADMIN
	      - NET_ADMIN
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  container_definitions = jsonencode([
	    {
	      name   = "agent"
	      image  = "registry.example.com/agent:5.2.0"
	      memory = 256
	      linuxParameters = {
	        capabilities = { add = ["SYS_ADMIN", "NET_ADMIN"] }
	      }
	    }
	  ])
	}
	```
