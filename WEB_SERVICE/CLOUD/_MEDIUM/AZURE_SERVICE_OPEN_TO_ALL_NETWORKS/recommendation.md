Refuse the networks that you do not name, and allow only the ones that need the service, such as your virtual network and your office:

=== "Terraform"

	```hcl
	resource "azurerm_key_vault" "shop" {
	  name                       = "example-shop"
	  resource_group_name        = azurerm_resource_group.shop.name
	  location                   = azurerm_resource_group.shop.location
	  tenant_id                  = data.azurerm_client_config.current.tenant_id
	  sku_name                   = "standard"
	  rbac_authorization_enabled = true

	  network_acls {
	    default_action             = "Deny"
	    bypass                     = "AzureServices"
	    ip_rules                   = ["203.0.113.0/24"]
	    virtual_network_subnet_ids = [azurerm_subnet.application.id]
	  }
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.KeyVault/vaults@2023-07-01' = {
	  name: 'example-shop'
	  location: location
	  properties: {
	    tenantId: subscription().tenantId
	    enableRbacAuthorization: true
	    sku: {
	      name: 'standard'
	      family: 'A'
	    }
	    networkAcls: {
	      defaultAction: 'Deny'
	      bypass: 'AzureServices'
	      ipRules: [
	        {
	          value: '203.0.113.0/24'
	        }
	      ]
	      virtualNetworkRules: [
	        {
	          id: applicationSubnetId
	        }
	      ]
	    }
	  }
	}
	```

When only applications in your virtual network use the service, turn off its public access and connect them through a private endpoint:

=== "Terraform"

	```hcl
	resource "azurerm_cosmosdb_account" "orders" {
	  name                          = "example-shop-orders"
	  resource_group_name           = azurerm_resource_group.shop.name
	  location                      = azurerm_resource_group.shop.location
	  offer_type                    = "Standard"
	  public_network_access_enabled = false

	  consistency_policy {
	    consistency_level = "Session"
	  }

	  geo_location {
	    location          = azurerm_resource_group.shop.location
	    failover_priority = 0
	  }
	}

	resource "azurerm_private_endpoint" "orders" {
	  name                = "orders"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  subnet_id           = azurerm_subnet.database.id

	  private_service_connection {
	    name                           = "orders"
	    private_connection_resource_id = azurerm_cosmosdb_account.orders.id
	    subresource_names              = ["Sql"]
	    is_manual_connection           = false
	  }
	}
	```

=== "Bicep"

	```bicep
	resource orders 'Microsoft.DocumentDB/databaseAccounts@2024-11-15' = {
	  name: 'example-shop-orders'
	  location: location
	  kind: 'GlobalDocumentDB'
	  properties: {
	    databaseAccountOfferType: 'Standard'
	    publicNetworkAccess: 'Disabled'
	    consistencyPolicy: {
	      defaultConsistencyLevel: 'Session'
	    }
	    locations: [
	      {
	        locationName: location
	        failoverPriority: 0
	      }
	    ]
	  }
	}

	resource endpoint 'Microsoft.Network/privateEndpoints@2024-05-01' = {
	  name: 'orders'
	  location: location
	  properties: {
	    subnet: {
	      id: databaseSubnetId
	    }
	    privateLinkServiceConnections: [
	      {
	        name: 'orders'
	        properties: {
	          privateLinkServiceId: orders.id
	          groupIds: ['Sql']
	        }
	      }
	    ]
	  }
	}
	```

- Before the change, check where your deployment pipeline runs. It also needs access, for example to create the secrets of the vault.
- `bypass = "AzureServices"` accepts only a fixed list of Microsoft services, such as Azure Backup. The address `0.0.0.0` in the firewall of a database, such as Cosmos DB, is different: it accepts every machine in Azure, the ones of other customers included.
- For Azure Cache for Redis, one firewall rule is enough to refuse all the other addresses.
- A private endpoint does not close the public address by itself. Turn off the public access as well.
- Use identities instead of access keys, so that there is no key to steal.
