Turn on the encryption of the resource:

=== "Terraform"

	```hcl
	resource "aws_db_instance" "orders" {
	  identifier                  = "orders"
	  engine                      = "postgres"
	  instance_class              = "db.t4g.medium"
	  allocated_storage           = 50
	  username                    = "orders_admin"
	  manage_master_user_password = true
	  storage_encrypted           = true
	  kms_key_id                  = aws_kms_key.data.arn
	}

	resource "aws_ebs_volume" "data" {
	  availability_zone = "eu-west-1a"
	  size              = 100
	  encrypted         = true
	  kms_key_id        = aws_kms_key.data.arn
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
	      StorageEncrypted: true
	      KmsKeyId: !GetAtt DataKey.Arn

	  Data:
	    Type: AWS::EC2::Volume
	    Properties:
	      AvailabilityZone: eu-west-1a
	      Size: 100
	      Encrypted: true
	      KmsKeyId: !GetAtt DataKey.Arn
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
	        storage_encrypted: true
	        kms_key_id: arn:aws:kms:eu-west-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab
	        publicly_accessible: false

	    - amazon.aws.ec2_vol:
	        name: data
	        availability_zone: eu-west-1a
	        volume_size: 100
	        volume_type: gp2
	        encrypted: true
	        kms_key_id: arn:aws:kms:eu-west-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab
	```

**This setting cannot be changed on an existing resource.** Terraform and CloudFormation may delete the resource and create an empty one. The Ansible modules show no error, but the resource stays without encryption. To keep the data, create a snapshot, copy it with encryption turned on, and create the new resource from the encrypted copy. Read the plan before you apply it.

- The KMS key is optional. Without it, AWS uses the default key of the service in your account. Use your own key when you need to control who can use it, or to share encrypted snapshots with another account.
- Turn on EBS encryption by default in each region that you use. In Terraform, use the `aws_ebs_encryption_by_default` resource. Every new disk is then encrypted.
- Delete the old snapshots that are not encrypted once the migration is finished.
