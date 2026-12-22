The policy gives full control: it allows the action `*` on the resource `*`, or it is the AWS policy `AdministratorAccess`. The user, the group or the role that receives it is a **full administrator of the AWS account**.

A policy that allows `iam:*` on the resource `*`, such as the AWS policy `IAMFullAccess`, has the same effect. An identity that can manage every user, role and policy can give itself all the other permissions.

The risk is highest when the policy is attached to an application, a server or a deployment pipeline. If an attacker steals the credentials of this identity, for example through a vulnerability in the application or a leaked access key, they control the whole account. They can read and delete all the data, create other users to keep their access, start expensive resources, and stop the logs that would reveal them.

The following configurations create a policy with full access:

=== "Terraform"

	```hcl
	resource "aws_iam_policy" "deploy" {
	  name = "deploy"

	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect   = "Allow"
	      Action   = "*"
	      Resource = "*"
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  DeployPolicy:
	    Type: AWS::IAM::ManagedPolicy
	    Properties:
	      ManagedPolicyName: deploy
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: "*"
	            Resource: "*"
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.iam_managed_policy:
	        name: shop-deploy
	        state: present
	        policy:
	          Version: "2012-10-17"
	          Statement:
	            - Effect: Allow
	              Action: "*"
	              Resource: "*"
	```
