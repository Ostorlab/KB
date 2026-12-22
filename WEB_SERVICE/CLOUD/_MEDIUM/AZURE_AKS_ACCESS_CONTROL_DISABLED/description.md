**Kubernetes RBAC** checks what each user and each workload can do in a cluster. AKS turns it on by default, but a cluster can be created without it.

Without RBAC, a valid identity is enough to do everything: read the secrets of all the applications, change these applications, and start new containers. This is also true for the **service account** that Kubernetes gives to each container.

An attacker who takes control of one small application then controls the whole cluster. From there, they can often use the identity of the nodes in Azure as well.

The following cluster has no access control:

=== "Terraform"

	```hcl
	resource "azurerm_kubernetes_cluster" "shop" {
	  name                              = "shop"
	  resource_group_name               = azurerm_resource_group.shop.name
	  location                          = azurerm_resource_group.shop.location
	  dns_prefix                        = "shop"
	  role_based_access_control_enabled = false

	  default_node_pool {
	    name       = "default"
	    node_count = 2
	    vm_size    = "Standard_D2s_v5"
	  }

	  identity {
	    type = "SystemAssigned"
	  }
	}
	```

=== "Bicep"

	```bicep
	resource cluster 'Microsoft.ContainerService/managedClusters@2024-09-01' = {
	  name: 'shop'
	  location: location
	  identity: {
	    type: 'SystemAssigned'
	  }
	  properties: {
	    dnsPrefix: 'shop'
	    enableRBAC: false
	    apiServerAccessProfile: {
	      enablePrivateCluster: true
	    }
	    agentPoolProfiles: [
	      {
	        name: 'system'
	        mode: 'System'
	        count: 3
	        vmSize: 'Standard_D2s_v5'
	      }
	    ]
	  }
	}
	```
