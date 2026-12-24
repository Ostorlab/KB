Remove the privileged mode. Both Kubernetes and Docker Compose run containers without it by default.

When the application needs one specific privilege, grant only that one. The example below drops all the capabilities and adds back `NET_BIND_SERVICE`, which allows a port below 1024. Add it only when the port cannot change: an application that listens on a higher port, such as 8080, needs no capability.

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: web
	spec:
	  containers:
	    - name: web
	      image: registry.example.com/web:1.4.2
	      securityContext:
	        privileged: false
	        allowPrivilegeEscalation: false
	        capabilities:
	          drop: ["ALL"]
	          add: ["NET_BIND_SERVICE"]
	```

=== "Docker Compose"

	```yaml
	services:
	  web:
	    image: registry.example.com/web:1.4.2
	    cap_drop:
	      - ALL
	    cap_add:
	      - NET_BIND_SERVICE
	    security_opt:
	      - no-new-privileges:true
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  container_definitions = jsonencode([
	    {
	      name       = "agent"
	      image      = "registry.example.com/agent:5.2.0"
	      memory     = 256
	      privileged = false
	      user       = "1000"
	    }
	  ])
	}
	```

- When the container needs a hardware device, expose that device only: use `devices` in Docker Compose, or a device plugin in Kubernetes.
- In Kubernetes, enforce the `baseline` or `restricted` Pod Security Standard on the namespace, so that privileged Pods are rejected when they are created.
- When a system component really needs the privileged mode, such as a storage or network driver, run it in a dedicated namespace and limit who can create Pods there.
