The function runs on a **deprecated runtime of AWS Lambda**. A runtime is the language and the operating system that AWS gives to the function, such as Python 3.8 on Amazon Linux 2. AWS updates them by itself, but only until the day of the deprecation, which the finding gives.

After this day, the function goes on running, but **AWS does not promise security fixes for its runtime any more**. New vulnerabilities of the language, of its standard library or of the system stay open. An attacker who can send data to the function, for example through an API, can try to exploit them to read the memory of the function, to stop it, or to run code with the permissions of its role.

A deprecated runtime is also a problem for the next change: AWS first blocks new functions with it, and later the updates of the existing ones.

The following functions use a deprecated runtime:

=== "Terraform"

	```hcl
	resource "aws_lambda_function" "orders" {
	  function_name = "orders"
	  role          = aws_iam_role.orders.arn
	  runtime       = "python3.8"
	  handler       = "orders.handle"
	  filename      = "orders.zip"
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Orders:
	    Type: AWS::Lambda::Function
	    Properties:
	      FunctionName: orders
	      Role: !GetAtt OrdersRole.Arn
	      Runtime: python3.8
	      Handler: orders.handle
	      Code:
	        S3Bucket: shop-code
	        S3Key: orders.zip
	```

=== "AWS SAM"

	```yaml
	Transform: AWS::Serverless-2016-10-31
	Resources:
	  Orders:
	    Type: AWS::Serverless::Function
	    Properties:
	      Runtime: python3.8
	      Handler: orders.handle
	      CodeUri: orders/
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - name: Create the orders function
	      amazon.aws.lambda:
	        name: orders
	        role: arn:aws:iam::123456789012:role/orders
	        runtime: python3.8
	        handler: orders.handle
	        zip_file: orders.zip
	```
