Create the cluster with RBAC, and manage the users with Microsoft Entra ID:

=== "Terraform"

	```hcl
	resource "azurerm_kubernetes_cluster" "shop" {
	  name                              = "shop"
	  resource_group_name               = azurerm_resource_group.shop.name
	  location                          = azurerm_resource_group.shop.location
	  dns_prefix                        = "shop"
	  role_based_access_control_enabled = true
	  local_account_disabled            = true

	  azure_active_directory_role_based_access_control {
	    azure_rbac_enabled     = true
	    admin_group_object_ids = [data.azuread_group.cluster_administrators.object_id]
	  }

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
	resource shop 'Microsoft.ContainerService/managedClusters@2024-09-01' = {
	  name: 'shop'
	  location: location
	  identity: {
	    type: 'SystemAssigned'
	  }
	  properties: {
	    dnsPrefix: 'shop'
	    enableRBAC: true
	    disableLocalAccounts: true
	    aadProfile: {
	      managed: true
	      enableAzureRBAC: true
	      adminGroupObjectIDs: [clusterAdministratorsGroupId]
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

- This setting cannot be changed on an existing cluster: Terraform replaces the cluster. Create a new one next to it, and move the applications one by one.
- Give each application its own service account, with only the permissions that it uses.
- Set `automountServiceAccountToken: false` for the applications that do not call the Kubernetes API.
