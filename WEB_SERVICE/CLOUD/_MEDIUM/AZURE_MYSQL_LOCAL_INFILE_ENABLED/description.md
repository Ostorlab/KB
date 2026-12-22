The MySQL command `LOAD DATA LOCAL INFILE` loads a file into a table. The file is not on the database server. It is **on the client**, so on the machine of the application that sends the query. The parameter `local_infile` allows this command.

When the application has a SQL injection, an attacker can run this command from it. The application then sends its own files to the database, such as its configuration or its keys, and the attacker reads them with a second query. The library that connects to MySQL must allow the command as well, which some libraries do by default.

The following parameter allows the command:

=== "Terraform"

	```hcl
	resource "azurerm_mysql_flexible_server_configuration" "local_infile" {
	  name                = "local_infile"
	  resource_group_name = azurerm_resource_group.shop.name
	  server_name         = azurerm_mysql_flexible_server.shop.name
	  value               = "ON"
	}
	```

=== "Bicep"

	```bicep
	resource localFiles 'Microsoft.DBforMySQL/flexibleServers/configurations@2023-12-30' = {
	  parent: server
	  name: 'local_infile'
	  properties: {
	    value: 'ON'
	    source: 'user-override'
	  }
	}
	```
