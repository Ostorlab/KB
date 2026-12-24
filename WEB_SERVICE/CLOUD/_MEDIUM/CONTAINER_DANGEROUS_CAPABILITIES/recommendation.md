Drop all the capabilities, and add back only the ones that the application needs. Most applications need none:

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
	        allowPrivilegeEscalation: false
	        capabilities:
	          drop: ["ALL"]
	```

=== "Docker Compose"

	```yaml
	services:
	  agent:
	    image: registry.example.com/agent:5.2.0
	    cap_drop:
	      - ALL
	    security_opt:
	      - no-new-privileges:true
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
	        capabilities = { drop = ["ALL"] }
	      }
	    }
	  ])
	}
	```

- To find the capability that an application needs, start it with none, read the error, and look up the operation that failed in the `capabilities(7)` manual page.
- Never use `ALL` in the list of added capabilities.
- When a component really needs a strong capability, such as a VPN client with `NET_ADMIN`, isolate this component in its own container and keep the rest of the application without it.
- In Kubernetes, enforce the `baseline` or `restricted` Pod Security Standard on the namespace. Both reject the capabilities listed in this finding.
