Require TLS. This is the default of these services, so you can also remove the settings:

=== "Terraform"

	```hcl
	resource "azurerm_storage_account" "files" {
	  name                       = "exampleshopfiles"
	  resource_group_name        = azurerm_resource_group.shop.name
	  location                   = azurerm_resource_group.shop.location
	  account_tier               = "Standard"
	  account_replication_type   = "ZRS"
	  https_traffic_only_enabled = true
	}

	resource "azurerm_redis_cache" "sessions" {
	  name                 = "example-shop-sessions"
	  resource_group_name  = azurerm_resource_group.shop.name
	  location             = azurerm_resource_group.shop.location
	  capacity             = 1
	  family               = "C"
	  sku_name             = "Standard"
	  non_ssl_port_enabled = false
	}

	resource "azurerm_postgresql_flexible_server_configuration" "tls" {
	  name      = "require_secure_transport"
	  server_id = azurerm_postgresql_flexible_server.orders.id
	  value     = "on"
	}
	```

- Before the change, update the clients that still connect without encryption. For Redis, the encrypted port is 6380. For PostgreSQL, use `sslmode=verify-full`, which also checks the certificate of the server.
- For the deployment of an application, set `ftps_state` to `Disabled`, or to `FtpsOnly` if a tool still needs FTP.
- Use an `https://` address for the servers behind API Management and for the webhooks.
- Replace the passwords and the keys that were sent without encryption.
