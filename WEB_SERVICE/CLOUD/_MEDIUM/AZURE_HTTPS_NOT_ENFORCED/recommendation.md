Refuse plain HTTP on the application. App Service then redirects each request to HTTPS:

=== "Terraform"

	```hcl
	resource "azurerm_linux_web_app" "shop" {
	  name                = "example-shop"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  service_plan_id     = azurerm_service_plan.shop.id
	  https_only          = true

	  site_config {}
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
	  }
	}
	```

On an Application Gateway, serve the application on a listener with a certificate, and keep the plain HTTP listener only to redirect:

=== "Terraform"

	```hcl
	resource "azurerm_application_gateway" "shop" {
	  # ...

	  http_listener {
	    name                           = "https"
	    frontend_ip_configuration_name = "public"
	    frontend_port_name             = "https"
	    protocol                       = "Https"
	    ssl_certificate_name           = "shop"
	  }

	  redirect_configuration {
	    name                 = "https"
	    redirect_type        = "Permanent"
	    target_listener_name = "https"
	    include_path         = true
	    include_query_string = true
	  }

	  request_routing_rule {
	    name                        = "redirect"
	    priority                    = 100
	    rule_type                   = "Basic"
	    http_listener_name          = "http"
	    redirect_configuration_name = "https"
	  }
	}
	```

- On Azure CDN, set `is_http_allowed` to `false`, or add a delivery rule that redirects to HTTPS. On Front Door, set `https_redirect_enabled` to `true` on each route.
- On Container Apps, keep `allow_insecure_connections` at `false`.
- Send the header `Strict-Transport-Security` from the application, so that browsers use HTTPS directly after the first visit.
- Mark the session cookies as `Secure`, so that a browser never sends them in plain HTTP.
