A container normally has its own file system and cannot see the files of the host. Mounting a **sensitive directory of the host**, such as `/`, `/etc`, `/root`, `/proc` or `/var/lib/kubelet`, breaks this separation.

The impact depends on the access given to the container:

- **With write access**, an attacker who controls the container can change the configuration of the host. For example, they can add a scheduled task in `/etc/cron.d` or an SSH key in `/root/.ssh`, and then run commands on the host as `root`.
- **With read-only access**, an attacker can still read the secrets stored on the host, such as password hashes, private keys, and the credentials that the node uses to talk to the Kubernetes API.

The following configurations give a container access to a sensitive directory:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: backup
	spec:
	  containers:
	    - name: backup
	      image: registry.example.com/backup:1.0.3
	      volumeMounts:
	        - name: host-etc
	          mountPath: /host/etc
	  volumes:
	    - name: host-etc
	      hostPath:
	        path: /etc
	```

=== "Docker Compose"

	```yaml
	services:
	  backup:
	    image: registry.example.com/backup:1.0.3
	    volumes:
	      - /etc:/host/etc
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  volume {
	    name      = "host"
	    host_path = "/"
	  }

	  container_definitions = jsonencode([
	    {
	      name   = "agent"
	      image  = "registry.example.com/agent:5.2.0"
	      memory = 256
	      mountPoints = [
	        { sourceVolume = "host", containerPath = "/host" }
	      ]
	    }
	  ])
	}
	```
