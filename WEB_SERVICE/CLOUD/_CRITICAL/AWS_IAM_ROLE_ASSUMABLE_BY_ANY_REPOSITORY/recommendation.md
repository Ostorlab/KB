Name the exact repository in the `sub` condition, and the branch or the environment that deploys. Use `StringEquals`, which does not read `*` as a wildcard:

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
	          "token.actions.githubusercontent.com:sub" = "repo:example-org/infrastructure:ref:refs/heads/main"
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
	                token.actions.githubusercontent.com:sub: repo:example-org/infrastructure:ref:refs/heads/main
	```

- For GitLab, the key is `gitlab.com:sub` and the value starts with `project_path:example-group/infrastructure:`.
- Some GitHub repositories use a subject that also contains the IDs of the owner and of the repository. Check the format that your repository sends before you change the condition.
- If you need several branches, use `StringLike` with a wildcard after the name of the repository only, such as `repo:example-org/infrastructure:*`. Any branch and any pull request of the repository that receives a token can then use the role.
- Give the role only the permissions that the pipeline needs.
- Search the CloudTrail logs for `AssumeRoleWithWebIdentity` events on this role with a subject that is not yours. If you find some, revoke the active sessions of the role and review what they did.
