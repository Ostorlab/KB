Remove the mount of the runtime socket. The right replacement depends on why the container needs it:

- **Building images**: use a builder that does not need the Docker daemon, such as BuildKit in rootless mode or Buildah.
- **Managing workloads in Kubernetes**: call the Kubernetes API with a dedicated service account, and give this account only the permissions it needs.
- **Collecting logs or metrics**: use the Kubernetes API, or an agent that runs on the host outside of a container.

When a container cannot work without the Docker API, do not mount the socket in it. Place a proxy between the two, and configure the proxy to accept only the required API calls. The application then talks to the proxy on a private network:

=== "Docker Compose"

	```yaml
	services:
	  monitor:
	    image: registry.example.com/monitor:3.0.1
	    environment:
	      DOCKER_HOST: tcp://docker-proxy:2375
	    networks:
	      - docker-api

	  docker-proxy:
	    # Only this service has access to the socket. It must filter the API calls.
	    image: registry.example.com/docker-api-proxy:1.0.0
	    volumes:
	      - /var/run/docker.sock:/var/run/docker.sock
	    networks:
	      - docker-api

	networks:
	  docker-api:
	    internal: true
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
	    }
	  ])
	}
	```

The proxy still has full access to the host, so it must be treated as a sensitive component: keep it minimal, do not publish its port, and never allow the calls that create containers or run commands in them.

In Kubernetes, enforce the `baseline` or `restricted` Pod Security Standard on the namespace. Both reject `hostPath` volumes, including the ones that expose a socket.
