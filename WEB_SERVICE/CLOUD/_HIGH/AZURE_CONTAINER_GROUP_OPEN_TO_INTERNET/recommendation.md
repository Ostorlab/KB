Expose only the port of the application. The containers of a group share the same network, so the application reaches the database on `localhost`, and the database needs no open port:

=== "Terraform"

	```hcl
	resource "azurerm_container_group" "shop" {
	  name                = "shop"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  os_type             = "Linux"
	  ip_address_type     = "Public"

	  container {
	    name   = "application"
	    image  = "registry.example.com/shop:1.4"
	    cpu    = "1"
	    memory = "2"

	    ports {
	      port     = 443
	      protocol = "TCP"
	    }
	  }

	  container {
	    name   = "database"
	    image  = "postgres:17"
	    cpu    = "1"
	    memory = "2"

	    secure_environment_variables = {
	      POSTGRES_PASSWORD = var.database_password
	    }
	  }
	}
	```

=== "Bicep"

	```bicep
	resource cache 'Microsoft.ContainerInstance/containerGroups@2023-05-01' = {
	  name: 'shop-cache'
	  location: location
	  properties: {
	    osType: 'Linux'
	    subnetIds: [
	      {
	        id: subnetId
	      }
	    ]
	    ipAddress: {
	      type: 'Private'
	      ports: [
	        {
	          port: 6379
	          protocol: 'TCP'
	        }
	      ]
	    }
	    containers: containers
	  }
	}
	```

When other machines of your network need the service, place the group in a subnet. It then has a private address only:

=== "Terraform"

	```hcl
	resource "azurerm_container_group" "database" {
	  name                = "database"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  os_type             = "Linux"
	  ip_address_type     = "Private"
	  subnet_ids          = [azurerm_subnet.database.id]

	  container {
	    name   = "database"
	    image  = "postgres:17"
	    cpu    = "1"
	    memory = "2"

	    secure_environment_variables = {
	      POSTGRES_PASSWORD = var.database_password
	    }

	    ports {
	      port     = 5432
	      protocol = "TCP"
	    }
	  }
	}
	```

- For data that must be kept, use a managed database, which has backups and its own network rules.
- Set a password on every service, even on a private address.
- If the port was open, look for unknown accounts and unknown data in the service, and replace its credentials.
