Create a private cluster. Its API then has only a private address, and the administrators and the deployment tools connect through your network, for example with a VPN:

=== "Terraform"

	```hcl
	resource "azurerm_kubernetes_cluster" "shop" {
	  name                    = "shop"
	  location                = azurerm_resource_group.shop.location
	  resource_group_name     = azurerm_resource_group.shop.name
	  dns_prefix              = "shop"
	  private_cluster_enabled = true

	  default_node_pool {
	    name           = "default"
	    node_count     = 2
	    vm_size        = "Standard_D2s_v5"
	    vnet_subnet_id = azurerm_subnet.nodes.id
	  }

	  identity {
	    type = "SystemAssigned"
	  }
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.ContainerService/managedClusters@2024-09-01' = {
	  name: 'shop'
	  location: location
	  identity: {
	    type: 'SystemAssigned'
	  }
	  properties: {
	    dnsPrefix: 'shop'
	    apiServerAccessProfile: {
	      enablePrivateCluster: true
	    }
	    agentPoolProfiles: [
	      {
	        name: 'default'
	        mode: 'System'
	        count: 2
	        vmSize: 'Standard_D2s_v5'
	        vnetSubnetID: nodesSubnetId
	      }
	    ]
	  }
	}
	```

This setting cannot be changed on an existing cluster: Terraform replaces the cluster. When this is not possible, limit the public address to known sources, such as your office, your VPN or your deployment tools:

=== "Terraform"

	```hcl
	resource "azurerm_kubernetes_cluster" "shop" {
	  # ...

	  api_server_access_profile {
	    authorized_ip_ranges = ["203.0.113.0/24"]
	  }
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.ContainerService/managedClusters@2024-09-01' = {
	  name: 'shop'
	  location: location
	  identity: {
	    type: 'SystemAssigned'
	  }
	  properties: {
	    dnsPrefix: 'shop'
	    apiServerAccessProfile: {
	      authorizedIPRanges: ['203.0.113.0/24']
	    }
	    agentPoolProfiles: [
	      {
	        name: 'default'
	        mode: 'System'
	        count: 2
	        vmSize: 'Standard_D2s_v5'
	      }
	    ]
	  }
	}
	```

- Before the change, check that your deployment pipeline connects from one of the authorized addresses.
- Turn off the local accounts of the cluster with `local_account_disabled`, and use Microsoft Entra ID, so that a stolen `kubeconfig` file is not enough to connect.
