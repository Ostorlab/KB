Azure Container Instances gives a public address to a container group, unless the configuration places the group in a virtual network. Every port of the group is then open to **the whole internet**. A virtual machine has a network security group that can limit the sources. A container group with a public address has none.

This is normal for a web application. It is dangerous for a database, a cache or a remote access service. An attacker who scans the addresses of Azure finds the port and can:

- Connect without credentials when the service does not ask for any, which is the default of the official Redis image.
- Try passwords without any limit from the network.
- Exploit a vulnerability of the service before it is corrected.

The following group gives its database to the internet, next to the web application:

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

	    ports {
	      port     = 5432
	      protocol = "TCP"
	    }
	  }
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.ContainerInstance/containerGroups@2023-05-01' = {
	  name: 'shop'
	  location: location
	  properties: {
	    osType: 'Linux'
	    ipAddress: {
	      type: 'Public'
	      ports: [
	        {
	          port: 443
	          protocol: 'TCP'
	        }
	        {
	          port: 5432
	          protocol: 'TCP'
	        }
	      ]
	    }
	    containers: [
	      {
	        name: 'application'
	        properties: {
	          image: 'registry.example.com/shop:1.4'
	          resources: {
	            requests: {
	              cpu: 1
	              memoryInGB: 2
	            }
	          }
	          ports: [
	            {
	              port: 443
	              protocol: 'TCP'
	            }
	          ]
	        }
	      }
	      {
	        name: 'database'
	        properties: {
	          image: 'postgres:17'
	          resources: {
	            requests: {
	              cpu: 1
	              memoryInGB: 2
	            }
	          }
	          environmentVariables: [
	            {
	              name: 'POSTGRES_PASSWORD'
	              secureValue: databasePassword
	            }
	          ]
	          ports: [
	            {
	              port: 5432
	              protocol: 'TCP'
	            }
	          ]
	        }
	      }
	    ]
	  }
	}
	```
