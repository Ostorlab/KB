Key Vault, Cosmos DB, Azure Cache for Redis and storage accounts each have a public address by default. Each one also has its own network rules, which choose who can connect:

- All of them accept **every network** as long as no rule exists.
- On Key Vault and storage accounts, the list of allowed addresses has no effect when `default_action` is `Allow`.

The service still asks for a key or an identity, so it does not give access by itself. But the network protection is missing, and an attacker can:

- Use a key, a connection string or a token from anywhere, once it is stolen from an application, a log or a repository.
- Exploit a vulnerability of the service itself, without entering your network first.

The following vault, database and storage account accept every network. In the storage account, the list of addresses suggests the opposite:

=== "Terraform"

	```hcl
	resource "azurerm_key_vault" "shop" {
	  name                       = "example-shop"
	  resource_group_name        = azurerm_resource_group.shop.name
	  location                   = azurerm_resource_group.shop.location
	  tenant_id                  = data.azurerm_client_config.current.tenant_id
	  sku_name                   = "standard"
	  rbac_authorization_enabled = true
	}

	resource "azurerm_cosmosdb_account" "orders" {
	  name                = "example-shop-orders"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  offer_type          = "Standard"

	  consistency_policy {
	    consistency_level = "Session"
	  }

	  geo_location {
	    location          = azurerm_resource_group.shop.location
	    failover_priority = 0
	  }
	}

	resource "azurerm_storage_account" "files" {
	  name                     = "exampleshopfiles"
	  resource_group_name      = azurerm_resource_group.shop.name
	  location                 = azurerm_resource_group.shop.location
	  account_tier             = "Standard"
	  account_replication_type = "ZRS"

	  network_rules {
	    default_action = "Allow"
	    ip_rules       = ["203.0.113.0/24"]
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
	  }
	}

	resource orders 'Microsoft.DocumentDB/databaseAccounts@2024-11-15' = {
	  name: 'example-shop-orders'
	  location: location
	  kind: 'GlobalDocumentDB'
	  properties: {
	    databaseAccountOfferType: 'Standard'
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

	resource files 'Microsoft.Storage/storageAccounts@2023-05-01' = {
	  name: 'exampleshopfiles'
	  location: location
	  kind: 'StorageV2'
	  sku: {
	    name: 'Standard_ZRS'
	  }
	  properties: {
	    networkAcls: {
	      defaultAction: 'Allow'
	      ipRules: [
	        {
	          value: '203.0.113.0/24'
	        }
	      ]
	    }
	  }
	}
	```
