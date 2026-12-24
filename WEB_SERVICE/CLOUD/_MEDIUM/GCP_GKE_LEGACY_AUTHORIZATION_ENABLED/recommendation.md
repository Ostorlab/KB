Turn off the legacy authorization:

=== "Terraform"

	```hcl
	resource "google_container_cluster" "shop" {
	  name               = "shop"
	  location           = "europe-west1"
	  initial_node_count = 1
	  enable_legacy_abac = false
	}
	```

Some applications may depend on the broad permissions. Before the change, find the ones that use the Kubernetes API, and give each one a role with only what it needs:

=== "Terraform"

	```hcl
	resource "kubernetes_role_v1" "deployer" {
	  metadata {
	    name      = "deployer"
	    namespace = "shop"
	  }

	  rule {
	    api_groups = ["apps"]
	    resources  = ["deployments"]
	    verbs      = ["get", "list", "watch", "patch"]
	  }
	}

	resource "kubernetes_role_binding_v1" "deployer" {
	  metadata {
	    name      = "deployer"
	    namespace = "shop"
	  }

	  role_ref {
	    api_group = "rbac.authorization.k8s.io"
	    kind      = "Role"
	    name      = kubernetes_role_v1.deployer.metadata[0].name
	  }

	  subject {
	    kind      = "ServiceAccount"
	    name      = "deployer"
	    namespace = "shop"
	  }
	}
	```

- Look for requests that fail after the change in the audit logs of the cluster.
- For the containers that do not use the Kubernetes API, set `automountServiceAccountToken: false`, so that they receive no token.
