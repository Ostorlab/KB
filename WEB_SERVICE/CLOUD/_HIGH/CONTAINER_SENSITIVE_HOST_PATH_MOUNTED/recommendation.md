Do not mount the directories of the host in a container. Store the data of the application in a volume managed by the platform, and pass its configuration with the dedicated objects:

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
	        - name: config
	          mountPath: /etc/backup
	          readOnly: true
	        - name: data
	          mountPath: /var/lib/backup
	  volumes:
	    - name: config
	      configMap:
	        name: backup-config
	    - name: data
	      persistentVolumeClaim:
	        claimName: backup-data
	```

=== "Docker Compose"

	```yaml
	services:
	  backup:
	    image: registry.example.com/backup:1.0.3
	    volumes:
	      - ./backup.conf:/etc/backup/backup.conf:ro
	      - backup-data:/var/lib/backup

	volumes:
	  backup-data:
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  volume {
	    name = "data"
	  }

	  container_definitions = jsonencode([
	    {
	      name   = "agent"
	      image  = "registry.example.com/agent:5.2.0"
	      memory = 256
	      mountPoints = [
	        { sourceVolume = "data", containerPath = "/data" }
	      ]
	    }
	  ])
	}
	```

When the container really needs files of the host, reduce what it can reach:

- Mount the exact file or the smallest directory, never a parent such as `/` or `/etc`.
- Mount it as read-only, with `readOnly: true` in Kubernetes or `:ro` in Docker Compose.
- Run the container with a user that is not `root`.
- In Kubernetes, enforce the `baseline` or `restricted` Pod Security Standard on every namespace that does not need the files of the host. Both reject `hostPath` volumes.
