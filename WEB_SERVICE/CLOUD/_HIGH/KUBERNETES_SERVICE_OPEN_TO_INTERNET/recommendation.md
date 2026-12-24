Use a service of type `ClusterIP` when only the workloads of the cluster need the port:

=== "Kubernetes"

	```yaml
	apiVersion: v1
	kind: Service
	metadata:
	  name: shop-database
	spec:
	  type: ClusterIP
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
	    type     = "ClusterIP"
	    selector = { app = "shop-database" }

	    port {
	      port = 5432
	    }
	  }
	}
	```

- When clients of your own network need the port, use an **internal load balancer**. It is an annotation that depends on the provider, such as `networking.gke.io/load-balancer-type: Internal`, `service.beta.kubernetes.io/azure-load-balancer-internal: "true"` or `service.beta.kubernetes.io/aws-load-balancer-scheme: internal`.
- When a few known addresses outside your network need it, list them in `loadBalancerSourceRanges`. Without this list, every address is accepted.
- For the access of a person, use `kubectl port-forward` or a VPN.
- In every case, keep authentication and TLS on the service itself.
- If the port was public, look at the logs of the service for connections that you do not recognize, and replace its passwords.
