Remove the settings that share the namespaces of the host. By default, each container gets its own. To make a service reachable, publish only the port it needs:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Pod
	metadata:
	  name: metrics
	  labels:
	    app: metrics
	spec:
	  containers:
	    - name: metrics
	      image: registry.example.com/metrics:0.9.4
	      ports:
	        - containerPort: 9100
	---
	apiVersion: v1
	kind: Service
	metadata:
	  name: metrics
	spec:
	  selector:
	    app: metrics
	  ports:
	    - port: 9100
	```

=== "Docker Compose"

	```yaml
	services:
	  metrics:
	    image: registry.example.com/metrics:0.9.4
	    ports:
	      - "127.0.0.1:9100:9100"
	```

=== "Terraform (Amazon ECS)"

	```hcl
	resource "aws_ecs_task_definition" "agent" {
	  family = "agent"

	  network_mode = "awsvpc"

	  container_definitions = jsonencode([
	    {
	      name   = "agent"
	      image  = "registry.example.com/agent:5.2.0"
	      memory = 256
	    }
	  ])
	}
	```

- In the Docker Compose example, the address `127.0.0.1` keeps the port reachable only from the host. When another machine reads the metrics, use an address of the host on a private network instead.
- When two containers must share memory or see each other's processes, share the namespace between these two containers only. Use `shareProcessNamespace: true` in a Kubernetes Pod, or `ipc: "service:<name>"` and `pid: "service:<name>"` in Docker Compose.
- Some system components, such as network plugins and node monitoring agents, need a namespace of the host. Share only the one they need, and run them in a dedicated namespace.
- In Kubernetes, enforce the `baseline` or `restricted` Pod Security Standard on the namespace. Both reject the Pods that share the namespaces of the host.
