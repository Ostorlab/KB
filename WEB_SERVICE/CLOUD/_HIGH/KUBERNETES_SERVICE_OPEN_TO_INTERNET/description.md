A service of type `LoadBalancer` asks the cloud provider for a load balancer. **By default, this load balancer has a public address and accepts every source.** Here, it gives access to a database or to an administration port.

Anyone on the internet can then connect to this port, and attackers scan the whole internet for such ports all the time. They can:

- Try passwords, with no limit on most databases.
- Use a vulnerability of the server that does not need an account.
- Read and change all the data, when the service has no password, which is the default of several databases such as Redis.

The authentication of the cluster does not protect this path, because the traffic goes directly to the container.

The following service publishes a PostgreSQL database:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Service
	metadata:
	  name: shop-database
	spec:
	  type: LoadBalancer
	  selector:
	    app: shop-database
	  ports:
	    - port: 5432
	```

=== "Terraform"

	```hcl
	resource "kubernetes_service_v1" "shop_database" {
	  metadata {
	    name = "shop-database"
	  }

	  spec {
	    type     = "LoadBalancer"
	    selector = { app = "shop-database" }

	    port {
	      port = 5432
	    }
	  }
	}
	```
