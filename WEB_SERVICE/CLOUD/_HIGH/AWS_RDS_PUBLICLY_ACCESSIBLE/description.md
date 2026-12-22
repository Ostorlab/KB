The database instance is configured as **publicly accessible**. Its DNS name then resolves to a public IP address when it is used from outside of its network, and the only remaining barrier is the security group.

If the security group is too open, now or after a later change, anyone on the internet can connect to the database. Attackers can then guess passwords, use leaked credentials, or exploit a vulnerability of the database engine. A database usually holds the most valuable data of an application, so a success leads directly to the theft or the destruction of this data.

The following configurations give a public address to a database:

=== "Terraform"

	```hcl
	resource "aws_db_instance" "orders" {
	  identifier                  = "orders"
	  engine                      = "postgres"
	  instance_class              = "db.t4g.medium"
	  allocated_storage           = 50
	  username                    = "orders_admin"
	  manage_master_user_password = true
	  publicly_accessible         = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Orders:
	    Type: AWS::RDS::DBInstance
	    Properties:
	      DBInstanceIdentifier: orders
	      Engine: postgres
	      DBInstanceClass: db.t4g.medium
	      AllocatedStorage: "50"
	      MasterUsername: orders_admin
	      ManageMasterUserPassword: true
	      PubliclyAccessible: true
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
	        publicly_accessible: true
	```
