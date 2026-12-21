An IAM role has a **trust policy** that says who can assume it. When this policy allows the principal `*` without a condition, it trusts everyone, including the users of AWS accounts that have no relation with yours.

An attacker needs only an AWS account of their own and the ARN of the role. The ARN contains the account ID and the name of the role, which are not secrets: they often appear in documentation, source code, error messages and public resources. The attacker calls `sts:AssumeRole`, receives temporary credentials, and can then do everything that the role allows. The impact goes from reading data to the full control of the account, depending on the permissions of the role.

`"Principal": "*"` and `"Principal": { "AWS": "*" }` both create this problem.

The following configurations let anyone assume the role:

=== "Terraform"

	```hcl
	resource "aws_iam_role" "reports" {
	  name = "reports"

	  assume_role_policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Action    = "sts:AssumeRole"
	      Principal = { AWS = "*" }
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ReportsRole:
	    Type: AWS::IAM::Role
	    Properties:
	      RoleName: reports
	      AssumeRolePolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: sts:AssumeRole
	            Principal:
	              AWS: "*"
	```
