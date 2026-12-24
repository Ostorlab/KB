Turn off the public access of the server, and connect your applications through a private endpoint in your virtual network:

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
	    object_id                   = var.administrators_group_id
	    azuread_authentication_only = true
	  }
	}

	resource "azurerm_private_endpoint" "shop_database" {
	  name                = "shop-database"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  subnet_id           = azurerm_subnet.private.id

	  private_service_connection {
	    name                           = "shop-database"
	    private_connection_resource_id = azurerm_mssql_server.shop.id
	    subresource_names              = ["sqlServer"]
	    is_manual_connection           = false
	  }
	}
	```

=== "Bicep"

	```bicep
	resource server 'Microsoft.Sql/servers@2023-08-01' = {
	  name: 'example-shop'
	  location: location
	  properties: {
	    version: '12.0'
	    publicNetworkAccess: 'Disabled'
	    administrators: {
	      administratorType: 'ActiveDirectory'
	      principalType: 'Group'
	      login: 'database-administrators'
	      sid: administratorsGroupId
	      tenantId: subscription().tenantId
	      azureADOnlyAuthentication: true
	    }
	  }
	}

	resource endpoint 'Microsoft.Network/privateEndpoints@2024-05-01' = {
	  name: 'shop-database'
	  location: location
	  properties: {
	    subnet: {
	      id: privateSubnetId
	    }
	    privateLinkServiceConnections: [
	      {
	        name: 'shop-database'
	        properties: {
	          privateLinkServiceId: server.id
	          groupIds: ['sqlServer']
	        }
	      }
	    ]
	  }
	}
	```

When the public access is needed, allow only known addresses, such as the ones of your office or your VPN:

=== "Terraform"

	```hcl
	resource "azurerm_mssql_firewall_rule" "office" {
	  name             = "office"
	  server_id        = azurerm_mssql_server.shop.id
	  start_ip_address = "203.0.113.0"
	  end_ip_address   = "203.0.113.255"
	}
	```

=== "Bicep"

	```bicep
	resource office 'Microsoft.Sql/servers/firewallRules@2023-08-01' = {
	  parent: server
	  name: 'office'
	  properties: {
	    startIpAddress: '203.0.113.0'
	    endIpAddress: '203.0.113.255'
	  }
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - azure.azcollection.azure_rm_sqlfirewallrule:
	        resource_group: shop
	        server_name: example-shop
	        name: office
	        start_ip_address: 203.0.113.0
	        end_ip_address: 203.0.113.255
	```

- Avoid the rule from `0.0.0.0` to `0.0.0.0` as well. It allows every Azure service, the ones of other customers included.
- If the database was open, check its logs for connections from unknown addresses, and change its passwords.
