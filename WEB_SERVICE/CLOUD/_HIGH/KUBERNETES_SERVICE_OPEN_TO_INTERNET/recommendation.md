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
- For Prometheus, Alertmanager and Pushgateway, turn on basic authentication and TLS with the option `--web.config.file`. Leave out the option `--web.enable-admin-api` of Prometheus, which allows the clients to delete its data.
- Never publish the CoreDNS server that the pods of the cluster use. When a separate CoreDNS server is for a few clients outside the cluster, keep its line `forward .` and accept only the addresses of these clients. The load balancer does it with `loadBalancerSourceRanges`. CoreDNS can also do it itself with its plugin `acl`, but then the service needs `externalTrafficPolicy: Local`: without this setting, CoreDNS sees the address of a node and not the one of the client.
- When a separate CoreDNS server must answer the whole internet for your own zones, remove its line `forward .`. It then refuses the questions about all the other names. Do not do this on the server of the cluster, because the pods need it to find external names.
- If the port was public, look at the logs of the service for connections that you do not recognize, and replace its passwords.
