Azure Cache for Redis asks each client for an access key or for an identity. When the cache is in a virtual network, the configuration can turn this off. Any machine of this network, or of a network connected to it, can then use the cache **without a password**.

A cache often contains sessions, tokens and personal data. An attacker who controls one machine or one container of the network can:

- Read the sessions of the users, and act in their place.
- Change the data, and so what the applications show or decide.
- Delete everything with one command.

The following cache does not ask for a password:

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
	    authentication_enabled = false
	  }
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
	      authnotrequired: 'true'
	    }
	  }
	}
	```
