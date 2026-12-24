TLS 1.0 and TLS 1.1 were published in 1999 and 2006. They use old algorithms, such as MD5 and SHA-1, and several attacks on them are known. The IETF, which writes the internet standards, deprecated both versions in March 2021 with RFC 8996, and current browsers refuse them.

App Service, Azure Functions, API Management and HDInsight still accept these versions when the configuration asks for it. Azure uses TLS 1.2 by default, so this setting lowers the protection.

An attacker between a client and the service can make an old client use the weak version, and then attack the encryption. This is difficult in practice, so the risk is low. But no current client needs these versions, and many security standards forbid them.

The following web application accepts TLS 1.0:

=== "Terraform"

	```hcl
	resource "azurerm_linux_web_app" "shop" {
	  name                = "example-shop"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  service_plan_id     = azurerm_service_plan.shop.id
	  https_only          = true

	  site_config {
	    minimum_tls_version = "1.0"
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
	      minTlsVersion: '1.0'
	    }
	  }
	}
	```
