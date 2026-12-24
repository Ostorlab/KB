A pipeline of GitHub Actions or GitLab can use an AWS role without a stored key. The provider signs a token for each run, and the trust policy of the role accepts the tokens of this provider. Every repository of the provider receives its tokens from the same address, including the repositories of people you do not know. The claims inside the token tell your repository from the others. The usual one is the **subject**, in the `sub` condition.

This trust policy does not limit the subject. The condition is missing, or it uses a wildcard in the place of the owner of the repository, such as `repo:*`. An attacker creates a free account, runs a pipeline in their own repository, and assumes the role. They need only the ARN of the role, which is often visible in public workflow files and logs.

A pipeline role usually deploys code or infrastructure, so the attacker often gets wide permissions on the account.

AWS now refuses to create or to update such a role when the condition is missing or is only a wildcard, but it does not check the existing roles. A value such as `repo:*` contains more than a wildcard, so do not rely on this check.

The following configurations let any GitHub repository assume the role:

=== "Terraform"

	```hcl
	resource "aws_iam_role" "deploy" {
	  name = "deploy"

	  assume_role_policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Action    = "sts:AssumeRoleWithWebIdentity"
	      Principal = { Federated = aws_iam_openid_connect_provider.github.arn }
	      Condition = {
	        StringEquals = {
	          "token.actions.githubusercontent.com:aud" = "sts.amazonaws.com"
	        }
	        StringLike = {
	          "token.actions.githubusercontent.com:sub" = "repo:*"
	        }
	      }
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  DeployRole:
	    Type: AWS::IAM::Role
	    Properties:
	      RoleName: deploy
	      AssumeRolePolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: sts:AssumeRoleWithWebIdentity
	            Principal:
	              Federated: !Sub arn:aws:iam::${AWS::AccountId}:oidc-provider/token.actions.githubusercontent.com
	            Condition:
	              StringEquals:
	                token.actions.githubusercontent.com:aud: sts.amazonaws.com
	              StringLike:
	                token.actions.githubusercontent.com:sub: repo:*
	```
