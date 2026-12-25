An Azure Container App has an ingress, which says who can connect to it. With an **external** ingress, the app is available at the address of its environment. This environment has a public address, so **the port of the app is open to the whole internet**, and no rule limits the addresses.

This is normal for a website. Here, the port belongs to a database, a message queue or a remote access service. An attacker who scans the addresses of Azure finds it and can:

- Connect without credentials when the service does not ask for any, which is the default of the official Redis image.
- Try passwords without any limit from the network.
- Use a vulnerability of the service before it is corrected.

The login that Container Apps can add to an app only works for HTTP, so it does not protect such a port.

The following app gives its Redis server to the internet:

=== "Terraform"

	```hcl
	resource "azurerm_container_app_environment" "shop" {
	  name                     = "shop"
	  resource_group_name      = azurerm_resource_group.shop.name
	  location                 = azurerm_resource_group.shop.location
	  infrastructure_subnet_id = azurerm_subnet.shop.id
	}

	resource "azurerm_container_app" "cache" {
	  name                         = "cache"
	  resource_group_name          = azurerm_resource_group.shop.name
	  container_app_environment_id = azurerm_container_app_environment.shop.id
	  revision_mode                = "Single"

	  template {
	    container {
	      name   = "cache"
	      image  = "redis:8.4"
	      cpu    = 0.5
	      memory = "1Gi"
	    }
	  }

	  ingress {
	    external_enabled = true
	    transport        = "tcp"
	    exposed_port     = 6379
	    target_port      = 6379

	    traffic_weight {
	      latest_revision = true
	      percentage      = 100
	    }
	  }
	}
	```

=== "Bicep"

	```bicep
	resource environment 'Microsoft.App/managedEnvironments@2025-01-01' = {
	  name: 'shop'
	  location: location
	  properties: {
	    vnetConfiguration: {
	      infrastructureSubnetId: subnetId
	    }
	  }
	}

	resource cache 'Microsoft.App/containerApps@2025-01-01' = {
	  name: 'cache'
	  location: location
	  properties: {
	    environmentId: environment.id
	    configuration: {
	      ingress: {
	        external: true
	        transport: 'tcp'
	        exposedPort: 6379
	        targetPort: 6379
	      }
	    }
	    template: {
	      containers: [
	        {
	          name: 'cache'
	          image: 'redis:8.4'
	        }
	      ]
	    }
	  }
	}
	```
