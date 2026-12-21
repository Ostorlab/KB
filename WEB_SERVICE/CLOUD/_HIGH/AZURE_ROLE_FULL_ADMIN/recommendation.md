Give the least powerful role that is enough, on the smallest scope. A pipeline that deploys one application needs a role on its resource group only:

=== "Terraform"

	```hcl
	resource "azurerm_role_assignment" "deployment" {
	  scope                = azurerm_resource_group.shop.id
	  role_definition_name = "Contributor"
	  principal_type       = "ServicePrincipal"
	  principal_id         = azurerm_user_assigned_identity.deployment.principal_id
	}
	```

In a custom role, list the actions that are used:

=== "Terraform"

	```hcl
	resource "azurerm_role_definition" "operator" {
	  name  = "operator"
	  scope = data.azurerm_subscription.current.id

	  permissions {
	    actions = [
	      "Microsoft.Compute/virtualMachines/read",
	      "Microsoft.Compute/virtualMachines/restart/action",
	    ]
	  }
	}
	```

- If a pipeline must give roles to other identities, add a condition to its role assignment, so that it can only give the roles you choose.
- For people, use Privileged Identity Management. They receive the role for a short time, after an approval.
- Keep a small number of owners in each subscription, and review the list regularly.
