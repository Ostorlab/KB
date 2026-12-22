Turn off the public access, and place the database in private subnets:

=== "Terraform"

	```hcl
	resource "aws_db_subnet_group" "private" {
	  name       = "private"
	  subnet_ids = [aws_subnet.private_a.id, aws_subnet.private_b.id]
	}

	resource "aws_db_instance" "orders" {
	  identifier                  = "orders"
	  engine                      = "postgres"
	  instance_class              = "db.t4g.medium"
	  allocated_storage           = 50
	  username                    = "orders_admin"
	  manage_master_user_password = true
	  storage_encrypted           = true
	  publicly_accessible         = false
	  db_subnet_group_name        = aws_db_subnet_group.private.name
	  vpc_security_group_ids      = [aws_security_group.database.id]
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  PrivateSubnets:
	    Type: AWS::RDS::DBSubnetGroup
	    Properties:
	      DBSubnetGroupDescription: Private subnets
	      SubnetIds:
	        - !Ref PrivateSubnetA
	        - !Ref PrivateSubnetB

	  Orders:
	    Type: AWS::RDS::DBInstance
	    Properties:
	      DBInstanceIdentifier: orders
	      Engine: postgres
	      DBInstanceClass: db.t4g.medium
	      AllocatedStorage: "50"
	      MasterUsername: orders_admin
	      ManageMasterUserPassword: true
	      StorageEncrypted: true
	      PubliclyAccessible: false
	      DBSubnetGroupName: !Ref PrivateSubnets
	      VPCSecurityGroups:
	        - !GetAtt DatabaseSecurityGroup.GroupId
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.rds_instance:
	        id: shop
	        engine: postgres
	        db_instance_class: db.t4g.micro
	        allocated_storage: 20
	        username: shop
	        password: "{{ lookup('amazon.aws.aws_secret', 'shop/database') }}"
	        storage_encrypted: true
	        publicly_accessible: false
	```

- Write the setting explicitly in CloudFormation. When it is missing, the result depends on the subnet group, and a database that uses the default one can become public. In Terraform, the default value is `false`.
- Allow only the security group of the application in the security group of the database.
- To connect from outside, use a VPN, or a tunnel through Session Manager.
- If the database was reachable from the internet, review its connection logs and change its passwords.
