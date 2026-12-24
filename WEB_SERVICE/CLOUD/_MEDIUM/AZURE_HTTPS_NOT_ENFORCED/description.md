HTTP sends everything in clear text: the pages, the passwords, the session cookies and the API tokens. HTTPS encrypts the same traffic and proves the identity of the server.

Several Azure services answer in plain HTTP until the configuration refuses it:

- **App Service, Azure Functions and Logic Apps** accept plain HTTP when `https_only` is not turned on.
- An **Application Gateway** serves the application in plain HTTP when a listener with the protocol `Http` sends the requests to the servers, instead of redirecting them.
- **Azure CDN** accepts plain HTTP by default. **Front Door** accepts it when its redirection to HTTPS is turned off.

A user who types an address without `https://`, or who follows an old link, then sends a request in plain HTTP. An attacker between this user and Azure, for example on the same Wi-Fi network, can:

- Read the passwords, the cookies and the personal data of the user.
- Change the page that the user receives, for example to add a false login form.

The following web application and gateway answer in plain HTTP:

=== "Terraform"

	```hcl
	resource "azurerm_linux_web_app" "shop" {
	  name                = "example-shop"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  service_plan_id     = azurerm_service_plan.shop.id
	  https_only          = false

	  site_config {}
	}

	resource "azurerm_application_gateway" "shop" {
	  # ...

	  frontend_ip_configuration {
	    name                 = "public"
	    public_ip_address_id = azurerm_public_ip.shop.id
	  }

	  http_listener {
	    name                           = "http"
	    frontend_ip_configuration_name = "public"
	    frontend_port_name             = "http"
	    protocol                       = "Http"
	  }

	  request_routing_rule {
	    name                       = "shop"
	    priority                   = 100
	    rule_type                  = "Basic"
	    http_listener_name         = "http"
	    backend_address_pool_name  = "shop"
	    backend_http_settings_name = "shop"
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
	    httpsOnly: false
	  }
	}

	resource gateway 'Microsoft.Network/applicationGateways@2024-05-01' = {
	  name: 'shop'
	  location: location
	  properties: {
	    // ...
	    frontendIPConfigurations: [
	      {
	        name: 'public'
	        properties: {
	          publicIPAddress: {
	            id: publicAddressId
	          }
	        }
	      }
	    ]
	    httpListeners: [
	      {
	        name: 'http'
	        properties: {
	          frontendIPConfiguration: {
	            id: resourceId('Microsoft.Network/applicationGateways/frontendIPConfigurations', 'shop', 'public')
	          }
	          frontendPort: {
	            id: resourceId('Microsoft.Network/applicationGateways/frontendPorts', 'shop', 'http')
	          }
	          protocol: 'Http'
	        }
	      }
	    ]
	    requestRoutingRules: [
	      {
	        name: 'shop'
	        properties: {
	          priority: 100
	          ruleType: 'Basic'
	          httpListener: {
	            id: resourceId('Microsoft.Network/applicationGateways/httpListeners', 'shop', 'http')
	          }
	          backendAddressPool: {
	            id: resourceId('Microsoft.Network/applicationGateways/backendAddressPools', 'shop', 'shop')
	          }
	          backendHttpSettings: {
	            id: resourceId('Microsoft.Network/applicationGateways/backendHttpSettingsCollection', 'shop', 'shop')
	          }
	        }
	      }
	    ]
	  }
	}
	```
