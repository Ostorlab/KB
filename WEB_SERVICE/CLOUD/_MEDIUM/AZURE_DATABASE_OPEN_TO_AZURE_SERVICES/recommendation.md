Remove the rule, and connect your applications through your virtual network. With a private endpoint, the database has an address in the network, and its public access can be turned off:

=== "Terraform"

	```hcl
	resource "azurerm_mssql_server" "shop" {
	  name                          = "example-shop"
	  resource_group_name           = azurerm_resource_group.shop.name
	  location                      = azurerm_resource_group.shop.location
	  version                       = "12.0"
	  public_network_access_enabled = false

	  azuread_administrator {
	    login_username              = "database-administrators"
	    object_id                   = data.azuread_group.database_administrators.object_id
	    azuread_authentication_only = true
	  }
	}

	resource "azurerm_private_endpoint" "shop" {
	  name                = "shop"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  subnet_id           = azurerm_subnet.database.id

	  private_service_connection {
	    name                           = "shop"
	    private_connection_resource_id = azurerm_mssql_server.shop.id
	    subresource_names              = ["sqlServer"]
	    is_manual_connection           = false
	  }
	}
	```

=== "Bicep"

	```bicep
	resource application 'Microsoft.Sql/servers/virtualNetworkRules@2023-08-01' = {
	  parent: server
	  name: 'application'
	  properties: {
	    virtualNetworkSubnetId: subnetId
	  }
	}
	```

- Before the change, list the services that connect to the database, such as App Service, Azure Functions or Data Factory, and connect each one to the virtual network.
- If a service cannot join the network, allow its outbound addresses only.
- Use Microsoft Entra ID instead of passwords, so that a stolen connection string is not enough to log in.
