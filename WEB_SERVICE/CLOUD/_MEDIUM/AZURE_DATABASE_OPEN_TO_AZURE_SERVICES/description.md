In the firewall of the Azure databases, the address `0.0.0.0` has a special meaning. It does not stand for one address, but for **all the addresses of Azure**. The portal calls this option "Allow Azure services and resources to access this server".

The name suggests that only your own services are accepted. In fact, the rule accepts every machine in Azure, in the subscription of any customer. An attacker creates an account, starts a virtual machine, and can then:

- Try passwords on the database, or use credentials that were stolen elsewhere.
- Exploit a vulnerability of the database before it is corrected.

Only the credentials of the database protect the data.

The following configuration opens a SQL server and a Cosmos DB account to all of Azure:

=== "Terraform"

	```hcl
	resource "azurerm_mssql_firewall_rule" "azure" {
	  name             = "azure"
	  server_id        = azurerm_mssql_server.shop.id
	  start_ip_address = "0.0.0.0"
	  end_ip_address   = "0.0.0.0"
	}

	resource "azurerm_cosmosdb_account" "orders" {
	  name                = "example-shop-orders"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  offer_type          = "Standard"
	  ip_range_filter     = ["0.0.0.0"]

	  consistency_policy {
	    consistency_level = "Session"
	  }

	  geo_location {
	    location          = azurerm_resource_group.shop.location
	    failover_priority = 0
	  }
	}
	```

=== "Bicep"

	```bicep
	resource azure 'Microsoft.Sql/servers/firewallRules@2023-08-01' = {
	  parent: server
	  name: 'azure'
	  properties: {
	    startIpAddress: '0.0.0.0'
	    endIpAddress: '0.0.0.0'
	  }
	}

	resource orders 'Microsoft.DocumentDB/databaseAccounts@2024-11-15' = {
	  name: 'example-shop-orders'
	  location: location
	  kind: 'GlobalDocumentDB'
	  properties: {
	    databaseAccountOfferType: 'Standard'
	    ipRules: [
	      {
	        ipAddressOrRange: '0.0.0.0'
	      }
	    ]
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
	```
