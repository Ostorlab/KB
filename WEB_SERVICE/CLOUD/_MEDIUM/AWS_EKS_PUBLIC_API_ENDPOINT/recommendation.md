Turn on the private endpoint, and turn off the public one. The administrators and the deployment tools then connect through the network of the cluster, for example with a VPN:

=== "Terraform"

	```hcl
	resource "aws_eks_cluster" "main" {
	  name     = "main"
	  role_arn = aws_iam_role.cluster.arn

	  vpc_config {
	    subnet_ids              = [aws_subnet.private_a.id, aws_subnet.private_b.id]
	    endpoint_private_access = true
	    endpoint_public_access  = false
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Cluster:
	    Type: AWS::EKS::Cluster
	    Properties:
	      Name: main
	      RoleArn: !GetAtt ClusterRole.Arn
	      ResourcesVpcConfig:
	        SubnetIds:
	          - !Ref PrivateSubnetA
	          - !Ref PrivateSubnetB
	        EndpointPrivateAccess: true
	        EndpointPublicAccess: false
	```

When the public endpoint is needed, limit it to known addresses, such as the ones of your office, your VPN or your deployment tools:

=== "Terraform"

	```hcl
	vpc_config {
	  subnet_ids              = [aws_subnet.private_a.id, aws_subnet.private_b.id]
	  endpoint_private_access = true
	  endpoint_public_access  = true
	  public_access_cidrs     = ["203.0.113.0/24"]
	}
	```

=== "CloudFormation"

	```yaml
	ResourcesVpcConfig:
	  SubnetIds:
	    - !Ref PrivateSubnetA
	    - !Ref PrivateSubnetB
	  EndpointPrivateAccess: true
	  EndpointPublicAccess: true
	  PublicAccessCidrs:
	    - 203.0.113.0/24
	```

- Keep the private endpoint on when you limit the public one. Without it, the nodes also use the public endpoint, and their addresses must be in the list.
- Before turning off the public endpoint, check that your deployment pipeline can reach the private one.
