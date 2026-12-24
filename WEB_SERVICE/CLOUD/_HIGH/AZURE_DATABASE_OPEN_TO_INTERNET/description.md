A firewall rule from `0.0.0.0` to `255.255.255.255` opens an Azure database to **every address on the internet**.

The managed databases of Azure, such as SQL Database, PostgreSQL and MySQL, have their own firewall. It refuses every connection until a rule allows a range of addresses, so this one rule removes the protection. Azure Cache for Redis uses the same kind of rules, but it accepts every address when it has no rule.

The name of the server is a public domain name, so an attacker who finds it can connect and:

- Try passwords, or credentials stolen elsewhere, without any limit from the network.
- Use a connection string that was leaked in source code or in a log, from anywhere.
- Exploit a vulnerability of the database before it is corrected.

This rule is often added to make a first test work, and stays afterwards.

The following configuration opens a SQL server to the internet:

=== "Terraform"

	```hcl
	resource "azurerm_mssql_firewall_rule" "everyone" {
	  name             = "everyone"
	  server_id        = azurerm_mssql_server.shop.id
	  start_ip_address = "0.0.0.0"
	  end_ip_address   = "255.255.255.255"
	}
	```

=== "Bicep"

	```bicep
	resource everyone 'Microsoft.Sql/servers/firewallRules@2023-08-01' = {
	  parent: server
	  name: 'everyone'
	  properties: {
	    startIpAddress: '0.0.0.0'
	    endIpAddress: '255.255.255.255'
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
	        name: everyone
	        start_ip_address: 0.0.0.0
	        end_ip_address: 255.255.255.255
	```
