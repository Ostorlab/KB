A service of type `LoadBalancer` asks the cloud provider for a load balancer. **By default, this load balancer has a public address and accepts every source.** Here, it gives access to a program that is not made for the public: a database, an administration or monitoring tool, or an open DNS resolver, which is a DNS server that looks up any name for everyone.

Anyone on the internet can then connect to this port, and attackers scan the whole internet for such ports all the time. They can:

- Try passwords, with no limit on most databases.
- Use a vulnerability of the server that does not need an account.
- Read and change all the data, when the service has no password, which is the default of several databases such as Redis.
- Read all the metrics of a monitoring tool such as Prometheus, which asks for no login by default. In Prometheus, the path `/api/v1/targets` also lists the address of each server that it watches.
- Send questions to an open DNS resolver with the forged address of a victim, so that the answers, which are longer, flood this victim. They can also ask for the internal names that the server knows.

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
