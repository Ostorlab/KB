Turn the parameter off:

=== "Terraform"

	```hcl
	resource "azurerm_mysql_flexible_server_configuration" "local_infile" {
	  name                = "local_infile"
	  resource_group_name = azurerm_resource_group.shop.name
	  server_name         = azurerm_mysql_flexible_server.shop.name
	  value               = "OFF"
	}
	```

=== "Bicep"

	```bicep
	resource localFiles 'Microsoft.DBforMySQL/flexibleServers/configurations@2023-12-30' = {
	  parent: server
	  name: 'local_infile'
	  properties: {
	    value: 'OFF'
	    source: 'user-override'
	  }
	}
	```

- If you load files from time to time, turn the parameter on only for this operation.
- Turn the command off in the library of the application too, for example with `mysqli.allow_local_infile = Off` in PHP.
- Use prepared statements, so that the input of a user can never become a part of a query.
