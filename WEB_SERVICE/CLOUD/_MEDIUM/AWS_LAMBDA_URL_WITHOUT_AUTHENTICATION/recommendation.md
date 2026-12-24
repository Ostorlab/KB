When only your own services call the function, require an AWS signature, and allow the role that needs it:

=== "Terraform"

	```hcl
	resource "aws_lambda_function_url" "export_orders" {
	  function_name      = aws_lambda_function.export_orders.function_name
	  authorization_type = "AWS_IAM"
	}

	resource "aws_lambda_permission" "url" {
	  function_name          = aws_lambda_function.export_orders.function_name
	  action                 = "lambda:InvokeFunctionUrl"
	  principal              = "arn:aws:iam::111122223333:role/reports"
	  function_url_auth_type = "AWS_IAM"
	}

	resource "aws_lambda_permission" "function" {
	  function_name            = aws_lambda_function.export_orders.function_name
	  action                   = "lambda:InvokeFunction"
	  principal                = "arn:aws:iam::111122223333:role/reports"
	  invoked_via_function_url = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ExportOrdersUrl:
	    Type: AWS::Lambda::Url
	    Properties:
	      TargetFunctionArn: !GetAtt ExportOrders.Arn
	      AuthType: AWS_IAM

	  UrlPermission:
	    Type: AWS::Lambda::Permission
	    Properties:
	      FunctionName: !Ref ExportOrders
	      Action: lambda:InvokeFunctionUrl
	      Principal: arn:aws:iam::111122223333:role/reports
	      FunctionUrlAuthType: AWS_IAM

	  FunctionPermission:
	    Type: AWS::Lambda::Permission
	    Properties:
	      FunctionName: !Ref ExportOrders
	      Action: lambda:InvokeFunction
	      Principal: arn:aws:iam::111122223333:role/reports
	      InvokedViaFunctionUrl: true
	```

- Terraform adds public permissions to the function when the type is `NONE`, and does not remove them later. After the change, check the policy of the function and delete the statements for the principal `*`.
- When users call the function, put an API Gateway in front of it with an authorizer, or check their session token in the code of the function.
- When a partner calls it as a webhook, check the signature of each request before any other work.
- If the URL must stay public, limit the concurrency of the function, and give its role only the permissions that it needs.
