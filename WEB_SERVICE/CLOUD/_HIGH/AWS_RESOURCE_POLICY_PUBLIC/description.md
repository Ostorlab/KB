Many AWS resources have a **policy of their own**, which says who can use them: message queues, notification topics, encryption keys, container repositories, secrets, Lambda functions and others. In such a policy, the principal `*` means everyone. Without a condition on the caller, the actions of the statement are open to any AWS account, and on some services to requests without any credentials.

The consequence depends on the resource and on the actions:

- **Queues and topics (SQS, SNS):** an attacker can read messages, or send false ones that the application trusts.
- **Keys and secrets (KMS, Secrets Manager):** an attacker can read a secret, or decrypt data obtained elsewhere.
- **Container repositories (ECR):** an attacker can download the images, with the code and the credentials that they may contain.
- **Functions (Lambda):** an attacker can run the function with data of their choice, and make the owner pay for it.
- **Email identities (SES):** an attacker can send emails in the name of your domain.
- **Endpoint services of a VPC:** when the service accepts every account without an approval, an attacker connects to the internal service behind it.

The attacker needs the name or the address of the resource. This is not a protection: account numbers and resource names appear in logs, public code and error messages.

The following configurations let anyone send messages to a queue and read them:

=== "Terraform"

	```hcl
	resource "aws_sqs_queue" "orders" {
	  name = "orders"
	}

	resource "aws_sqs_queue_policy" "orders" {
	  queue_url = aws_sqs_queue.orders.id
	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Principal = "*"
	      Action    = ["sqs:SendMessage", "sqs:ReceiveMessage"]
	      Resource  = aws_sqs_queue.orders.arn
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Orders:
	    Type: AWS::SQS::Queue
	    Properties:
	      QueueName: orders

	  OrdersPolicy:
	    Type: AWS::SQS::QueuePolicy
	    Properties:
	      Queues:
	        - !Ref Orders
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Principal: "*"
	            Action:
	              - sqs:SendMessage
	              - sqs:ReceiveMessage
	            Resource: !GetAtt Orders.Arn
	```
