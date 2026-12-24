The **API endpoint** of an EKS cluster is used to control the whole cluster. By default, EKS makes it public and accepts connections from every address (`0.0.0.0/0`).

The endpoint still requires an AWS identity and the right Kubernetes permissions, so it does not give access by itself. But the network protection is missing, and an attacker can:

- Use stolen AWS credentials or a stolen service account token from anywhere, without entering your network first.
- Exploit a vulnerability of the Kubernetes API server, or a permission granted to anonymous users by mistake.

The following configurations leave the endpoint open to the internet. The result is the same when the two public access settings are missing, because these are the default values:

=== "Terraform"

	```hcl
	resource "aws_eks_cluster" "main" {
	  name     = "main"
	  role_arn = aws_iam_role.cluster.arn

	  vpc_config {
	    subnet_ids             = [aws_subnet.private_a.id, aws_subnet.private_b.id]
	    endpoint_public_access = true
	    public_access_cidrs    = ["0.0.0.0/0"]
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
	        EndpointPublicAccess: true
	        PublicAccessCidrs:
	          - 0.0.0.0/0
	```
