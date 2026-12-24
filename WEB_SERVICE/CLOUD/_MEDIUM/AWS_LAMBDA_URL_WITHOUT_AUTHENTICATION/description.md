A **function URL** is a public HTTPS address that runs a Lambda function. With the authentication type `NONE`, Lambda does not check the caller. Any request that reaches the address runs the function.

This is correct for a website or for a webhook that checks the requests in its own code. In the other cases, an attacker who finds the address can use the function, with the data that they choose and with the permissions of the role of the function. They can read what it returns, change what it manages, and call it many times to increase the bill or to use the capacity of the other functions of the account. The address contains a random identifier, but it appears in browsers, logs and mobile applications, so it does not stay secret.

The following configurations create a URL without authentication:

=== "Terraform"

	```hcl
	resource "aws_lambda_function_url" "export_orders" {
	  function_name      = aws_lambda_function.export_orders.function_name
	  authorization_type = "NONE"
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ExportOrdersUrl:
	    Type: AWS::Lambda::Url
	    Properties:
	      TargetFunctionArn: !GetAtt ExportOrders.Arn
	      AuthType: NONE
	```
