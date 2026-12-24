A Cognito **identity pool** gives temporary AWS credentials to the users of an application, so the application can call AWS services directly. When the access of guests is on, the pool gives these credentials to anyone, without a login.

The only thing that an attacker needs is the ID of the pool. It is not a secret: it is in the code of the mobile application or of the website. With it, they ask for credentials from their own machine and use them with any tool.

The credentials have the permissions of the role for guests. If this role can read a bucket, a table or a queue, then everyone on the internet can. This mistake is common, because the same role is often reused for the users who are logged in.

The following configurations give credentials to guests:

=== "Terraform"

	```hcl
	resource "aws_cognito_identity_pool" "app" {
	  identity_pool_name               = "shop"
	  allow_unauthenticated_identities = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  AppIdentities:
	    Type: AWS::Cognito::IdentityPool
	    Properties:
	      IdentityPoolName: shop
	      AllowUnauthenticatedIdentities: true
	```
