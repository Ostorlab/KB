**Encryption at rest** protects the data when someone gets access to the storage itself, and not through the application. Several services do not use it unless it is requested: RDS, Neptune and DocumentDB databases, OpenSearch domains, Kinesis streams, DAX clusters, ElastiCache for Redis, the disks of WorkSpaces, the cache of API Gateway, and EBS disks, unless encryption is turned on for the disks of the whole account and region. Other services, such as Redshift and SQS, encrypt by default, but the configuration can turn it off.

Without encryption, the snapshots and the backups of the resource are not encrypted either. An attacker who obtains the right to copy or share a snapshot can restore it in their own account and read all the data. With encryption, they also need access to the KMS key, which has its own permissions and its own logs. Several regulations and standards also require encryption for personal and payment data.

The following configurations create a database and a disk without encryption:

=== "Terraform"

	```hcl
	resource "aws_db_instance" "orders" {
	  identifier                  = "orders"
	  engine                      = "postgres"
	  instance_class              = "db.t4g.medium"
	  allocated_storage           = 50
	  username                    = "orders_admin"
	  manage_master_user_password = true
	  storage_encrypted           = false
	}

	resource "aws_ebs_volume" "data" {
	  availability_zone = "eu-west-1a"
	  size              = 100
	  encrypted         = false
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
	      StorageEncrypted: false

	  Data:
	    Type: AWS::EC2::Volume
	    Properties:
	      AvailabilityZone: eu-west-1a
	      Size: 100
	      Encrypted: false
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.rds_instance:
	        id: orders
	        engine: postgres
	        db_instance_class: db.t4g.medium
	        allocated_storage: 50
	        username: orders_admin
	        password: "{{ lookup('amazon.aws.aws_secret', 'orders/database') }}"
	        storage_encrypted: false
	        publicly_accessible: false

	    - amazon.aws.ec2_vol:
	        name: data
	        availability_zone: eu-west-1a
	        volume_size: 100
	        volume_type: gp2
	        encrypted: false
	```
