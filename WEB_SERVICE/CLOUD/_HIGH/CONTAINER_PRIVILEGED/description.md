A **privileged container** runs with almost none of the restrictions that normally separate a container from its host. The container receives every Linux capability, it can access all the devices of the host, and the default seccomp and AppArmor profiles no longer apply to it.

An attacker who gains code execution in such a container, for example through a vulnerability in the application or a compromised dependency, does not need another exploit to leave it. They can mount the disk of the host from inside the container, read and change any file on it, and run commands on the host as `root`. From there, they can reach the other containers on the same machine, together with their secrets and credentials.

The following configurations run a container in privileged mode:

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
	        privileged: true
	```

=== "Docker Compose"

	```yaml
	services:
	  web:
	    image: registry.example.com/web:1.4.2
	    privileged: true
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
	      privileged = true
	    }
	  ])
	}
	```
