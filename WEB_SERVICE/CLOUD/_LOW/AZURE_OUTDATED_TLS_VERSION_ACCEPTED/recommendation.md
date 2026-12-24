Require TLS 1.2 at least, for the application and for its deployment site:

=== "Terraform"

	```hcl
	resource "azurerm_linux_web_app" "shop" {
	  name                = "example-shop"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  service_plan_id     = azurerm_service_plan.shop.id
	  https_only          = true

	  site_config {
	    minimum_tls_version     = "1.2"
	    scm_minimum_tls_version = "1.2"
	  }
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.Web/sites@2024-04-01' = {
	  name: 'example-shop'
	  location: location
	  properties: {
	    serverFarmId: plan.id
	    httpsOnly: true
	    siteConfig: {
	      minTlsVersion: '1.2'
	      scmMinTlsVersion: '1.2'
	    }
	  }
	}
	```

On API Management, turn off the old versions for the clients and for the servers behind the gateway:

=== "Terraform"

	```hcl
	resource "azurerm_api_management" "shop" {
	  # ...

	  security {
	    frontend_ssl30_enabled = false
	    frontend_tls10_enabled = false
	    frontend_tls11_enabled = false
	    backend_ssl30_enabled  = false
	    backend_tls10_enabled  = false
	    backend_tls11_enabled  = false
	  }
	}
	```

- Before the change, look for clients that cannot use TLS 1.2, such as old devices or old versions of Java and .NET, and update them.
- Use TLS 1.3 as the minimum when you control all the clients.
