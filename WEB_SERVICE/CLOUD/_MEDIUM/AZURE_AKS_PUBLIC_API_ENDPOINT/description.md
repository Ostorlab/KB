The **API server** of an AKS cluster is used to control the whole cluster. By default, AKS gives it a public address and accepts connections from everywhere.

The API still requires valid credentials, so it does not give access by itself. But the network protection is missing, and an attacker can:

- Use a stolen `kubeconfig` file or a stolen service account token from anywhere, without entering your network first.
- Exploit a vulnerability of the Kubernetes API server, or a permission granted to anonymous users by mistake.

The following cluster is open to the internet, because it is not private and has no list of authorized addresses:

=== "Terraform"

	```hcl
	resource "azurerm_kubernetes_cluster" "shop" {
	  name                = "shop"
	  location            = azurerm_resource_group.shop.location
	  resource_group_name = azurerm_resource_group.shop.name
	  dns_prefix          = "shop"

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
	    apiServerAccessProfile: {
	      enablePrivateCluster: false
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
