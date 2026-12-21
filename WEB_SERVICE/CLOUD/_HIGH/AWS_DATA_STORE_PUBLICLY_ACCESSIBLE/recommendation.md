Turn off the public access, and place the service in private subnets:

=== "Terraform"

	```hcl
	resource "aws_redshift_subnet_group" "private" {
	  name       = "private"
	  subnet_ids = [aws_subnet.private_a.id, aws_subnet.private_b.id]
	}

	resource "aws_redshift_cluster" "reports" {
	  cluster_identifier        = "reports"
	  node_type                 = "ra3.large"
	  master_username           = "reports_admin"
	  manage_master_password    = true
	  publicly_accessible       = false
	  cluster_subnet_group_name = aws_redshift_subnet_group.private.name
	  vpc_security_group_ids    = [aws_security_group.warehouse.id]
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  PrivateSubnets:
	    Type: AWS::Redshift::ClusterSubnetGroup
	    Properties:
	      Description: Private subnets
	      SubnetIds:
	        - !Ref PrivateSubnetA
	        - !Ref PrivateSubnetB

	  Reports:
	    Type: AWS::Redshift::Cluster
	    Properties:
	      ClusterIdentifier: reports
	      ClusterType: single-node
	      NodeType: ra3.large
	      DBName: reports
	      MasterUsername: reports_admin
	      ManageMasterPassword: true
	      PubliclyAccessible: false
	      ClusterSubnetGroupName: !Ref PrivateSubnets
	      VpcSecurityGroupIds:
	        - !GetAtt WarehouseSecurityGroup.GroupId
	```

- For Amazon MSK, set the type of the public access to `DISABLED`.
- On some services, such as Amazon MQ, this setting cannot be changed on an existing resource. Read the plan before you apply it, because the resource may be replaced.
- Allow only the security groups of the applications that use the service.
- To connect from outside, use a VPN, or a tunnel through Session Manager.
- If the service was reachable from the internet, review its connection logs and change its passwords.
