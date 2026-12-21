Three kinds of permissions give full control of an Azure subscription:

- The role `Owner`, which allows every action, the management of the permissions included.
- The role `User Access Administrator`, which can only manage permissions. Its owner can give the role `Owner` to anyone, itself included.
- A custom role that allows the action `*` without excluding the management of the permissions.

These roles are dangerous on the identity of an application, a virtual machine or a deployment pipeline. An attacker who takes control of it can read all the data of the subscription, delete the resources and their backups, and create new accounts to keep the access.

The following configurations give full control of the subscription:

=== "Terraform"

	```hcl
	resource "azurerm_role_assignment" "deployment" {
	  scope                = data.azurerm_subscription.current.id
	  role_definition_name = "Owner"
	  principal_type       = "ServicePrincipal"
	  principal_id         = azurerm_user_assigned_identity.deployment.principal_id
	}

	resource "azurerm_role_definition" "operator" {
	  name  = "operator"
	  scope = data.azurerm_subscription.current.id

	  permissions {
	    actions = ["*"]
	  }
	}
	```
