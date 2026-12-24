Remove the setting, because the authentication is on by default. Accept the identities of Microsoft Entra ID, so that the applications need no shared key:

=== "Terraform"

	```hcl
	resource "azurerm_redis_cache" "sessions" {
	  name                = "example-shop-sessions"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  capacity            = 1
	  family              = "P"
	  sku_name            = "Premium"
	  subnet_id           = azurerm_subnet.cache.id

	  redis_configuration {
	    active_directory_authentication_enabled = true
	  }
	}

	resource "azurerm_redis_cache_access_policy_assignment" "shop" {
	  name               = "shop"
	  redis_cache_id     = azurerm_redis_cache.sessions.id
	  access_policy_name = "Data Contributor"
	  object_id          = azurerm_user_assigned_identity.shop.principal_id
	  object_id_alias    = "shop"
	}
	```

=== "Bicep"

	```bicep
	resource sessions 'Microsoft.Cache/redis@2024-11-01' = {
	  name: 'example-shop-sessions'
	  location: location
	  properties: {
	    subnetId: cacheSubnetId
	    sku: {
	      name: 'Premium'
	      family: 'P'
	      capacity: 1
	    }
	    redisConfiguration: {
	      'aad-enabled': 'true'
	    }
	  }
	}

	resource shop 'Microsoft.Cache/redis/accessPolicyAssignments@2024-11-01' = {
	  parent: sessions
	  name: 'shop'
	  properties: {
	    accessPolicyName: 'Data Contributor'
	    objectId: shopPrincipalId
	    objectIdAlias: 'shop'
	  }
	}
	```

- Update the applications before the change: a client without a password is refused as soon as the authentication is on.
- If you use access keys, keep them in Key Vault and replace them regularly.
- Limit the machines that can reach the subnet of the cache with a network security group.
