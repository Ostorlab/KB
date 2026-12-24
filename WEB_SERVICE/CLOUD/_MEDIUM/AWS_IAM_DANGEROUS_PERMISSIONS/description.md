The policy looks limited, because it does not allow every action. But it allows a sensitive action on **every resource**, and this action is enough to get much more than the policy says. The finding names the actions. They belong to one of these groups:

- **Change the permissions.** With `iam:AttachRolePolicy`, `iam:PutRolePolicy` or `iam:CreatePolicyVersion`, the owner of the policy gives itself any permission, and becomes administrator.
- **Use the identity of someone else.** With `iam:CreateAccessKey` or `iam:UpdateLoginProfile`, it logs in as any user. With `iam:UpdateAssumeRolePolicy`, it takes any role.
- **Run code with another role.** With `iam:PassRole` and an action that starts a server, a function or a stack, it runs its own code with the most powerful role of the account. With `lambda:UpdateFunctionCode` or `ssm:SendCommand`, it uses the role of a function or a server that exists.
- **Read every secret.** With `secretsmanager:GetSecretValue`, it reads the passwords and the keys of all the applications, also the ones of the administrators.

The risk is the highest for the role of an application or of a server. An attacker who finds a vulnerability in the application receives the credentials of its role, and goes from one application to the whole account.

The following configurations let a worker read all the secrets and start servers with any role:

=== "Terraform"

	```hcl
	resource "aws_iam_role_policy" "worker" {
	  name = "worker"
	  role = aws_iam_role.worker.id

	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [
	      {
	        Effect   = "Allow"
	        Action   = "secretsmanager:GetSecretValue"
	        Resource = "*"
	      },
	      {
	        Effect   = "Allow"
	        Action   = ["ec2:RunInstances", "iam:PassRole"]
	        Resource = "*"
	      }
	    ]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  WorkerPolicy:
	    Type: AWS::IAM::RolePolicy
	    Properties:
	      PolicyName: worker
	      RoleName: !Ref WorkerRole
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: secretsmanager:GetSecretValue
	            Resource: "*"
	          - Effect: Allow
	            Action:
	              - ec2:RunInstances
	              - iam:PassRole
	            Resource: "*"
	```
