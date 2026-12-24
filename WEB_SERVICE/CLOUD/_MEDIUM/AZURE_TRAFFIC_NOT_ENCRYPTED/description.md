TLS encrypts the connection between a client and a service, and proves the identity of the service. The Azure data services require it by default, but the configuration can turn this off. Other services can also send data without encryption:

- A **storage account** accepts plain HTTP when secure transfer is not required.
- **Azure Cache for Redis** can open a second port, 6379, without encryption.
- **Azure Database for MySQL and PostgreSQL** accept plain connections when the parameter `require_secure_transport` is off.
- **App Service** accepts plain FTP for the deployment of the code when `ftps_state` is `AllAllowed`.
- An API gateway or a webhook sends its requests in clear text when the address of the server starts with `http://`.

A client can then connect without encryption, and nobody notices, because everything works. An attacker who can read the traffic gets the data. They also get the password, the access key or the token that the client sends, and they can use it later from somewhere else.

The following configuration turns off the encryption of the connections:

=== "Terraform"

	```hcl
	resource "azurerm_storage_account" "files" {
	  name                       = "exampleshopfiles"
	  resource_group_name        = azurerm_resource_group.shop.name
	  location                   = azurerm_resource_group.shop.location
	  account_tier               = "Standard"
	  account_replication_type   = "ZRS"
	  https_traffic_only_enabled = false
	}

	resource "azurerm_redis_cache" "sessions" {
	  name                 = "example-shop-sessions"
	  resource_group_name  = azurerm_resource_group.shop.name
	  location             = azurerm_resource_group.shop.location
	  capacity             = 1
	  family               = "C"
	  sku_name             = "Standard"
	  non_ssl_port_enabled = true
	}

	resource "azurerm_postgresql_flexible_server_configuration" "tls" {
	  name      = "require_secure_transport"
	  server_id = azurerm_postgresql_flexible_server.orders.id
	  value     = "off"
	}
	```

=== "Bicep"

	```bicep
	resource files 'Microsoft.Storage/storageAccounts@2023-05-01' = {
	  name: 'exampleshopfiles'
	  location: location
	  kind: 'StorageV2'
	  sku: {
	    name: 'Standard_ZRS'
	  }
	  properties: {
	    supportsHttpsTrafficOnly: false
	  }
	}

	resource sessions 'Microsoft.Cache/redis@2024-11-01' = {
	  name: 'example-shop-sessions'
	  location: location
	  properties: {
	    enableNonSslPort: true
	    sku: {
	      name: 'Standard'
	      family: 'C'
	      capacity: 1
	    }
	  }
	}

	resource tls 'Microsoft.DBforPostgreSQL/flexibleServers/configurations@2024-08-01' = {
	  parent: orders
	  name: 'require_secure_transport'
	  properties: {
	    value: 'off'
	    source: 'user-override'
	  }
	}
	```
