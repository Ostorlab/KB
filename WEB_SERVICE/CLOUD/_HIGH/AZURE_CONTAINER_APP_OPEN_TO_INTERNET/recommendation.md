**Use an internal ingress when only the other apps of the same environment need the service.** They reach it with its name and its port:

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
	    external_enabled = false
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
	        external: false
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

- When machines of your own network need the service, create an internal environment, with `internal_load_balancer_enabled = true` in Terraform or `internal: true` in the `vnetConfiguration` of a template. An external ingress then only accepts clients of the virtual network. This setting cannot be changed later, so it needs a new environment.
- When a few known addresses outside of your network need it, name them in `ip_security_restriction` in Terraform, or in `ipSecurityRestrictions` in a template.
- Set a password on every service, even when only the other apps can connect to it.
- For data that must be kept, use a managed database, which has backups and its own network rules.
- If the port was open, look for unknown accounts and unknown data in the service, and replace its credentials.
