Turn off the anonymous downloads, and give a role to the identities that use the images:

=== "Terraform"

	```hcl
	resource "azurerm_container_registry" "shop" {
	  name                   = "exampleshop"
	  resource_group_name    = azurerm_resource_group.shop.name
	  location               = azurerm_resource_group.shop.location
	  sku                    = "Standard"
	  anonymous_pull_enabled = false
	}

	resource "azurerm_role_assignment" "cluster_images" {
	  scope                = azurerm_container_registry.shop.id
	  role_definition_name = "AcrPull"
	  principal_id         = azurerm_kubernetes_cluster.shop.kubelet_identity[0].object_id
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.ContainerRegistry/registries@2025-04-01' = {
	  name: 'exampleshop'
	  location: location
	  sku: {
	    name: 'Standard'
	  }
	  properties: {
	    anonymousPullEnabled: false
	  }
	}

	resource clusterImages 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
	  scope: shop
	  name: guid(shop.id, clusterIdentityId, 'acr-pull')
	  properties: {
	    principalId: clusterIdentityId
	    principalType: 'ServicePrincipal'
	    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7f951dda-4ed3-4680-a7ca-43fe172d538d')
	  }
	}
	```

- If some images are made for the public, publish them from a separate registry that contains nothing else.
- Replace the secrets that the images contain, and give them to the containers when they start, for example from Azure Key Vault.
