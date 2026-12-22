The function accepts calls from an AWS service, such as API Gateway, S3 or SNS. The permission names the service, but it does not say **for which account or which resource** the service works.

These services work for all the customers of AWS. Someone with their own account can create an API, a bucket or a topic there, and connect it to your function by its ARN. The service then calls your function, because the permission allows it. This is known as the *confused deputy* problem.

The attacker chooses the content of the event. The call does not go through your own API, so its login, its limits and its firewall do not apply. If the function trusts the event, for example the identity of the user that API Gateway normally adds, the attacker writes this identity.

The attacker needs the ARN of the function, which contains the number of the account, the region and the name of the function. Such information is often in logs, in public code and in error messages, or easy to guess.

The following configurations accept the calls of any API of any account:

=== "Terraform"

	```hcl
	resource "aws_lambda_permission" "api" {
	  statement_id  = "AllowApiGateway"
	  action        = "lambda:InvokeFunction"
	  function_name = aws_lambda_function.orders.function_name
	  principal     = "apigateway.amazonaws.com"
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ApiPermission:
	    Type: AWS::Lambda::Permission
	    Properties:
	      Action: lambda:InvokeFunction
	      FunctionName: !Ref OrdersFunction
	      Principal: apigateway.amazonaws.com
	```
