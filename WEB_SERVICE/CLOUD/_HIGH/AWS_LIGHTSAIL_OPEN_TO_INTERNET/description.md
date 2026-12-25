Amazon Lightsail has its own network protection, which is not the one of the other AWS services. An instance has a public address and a simple firewall. **A rule of this firewall without addresses accepts the whole internet.** A database has no firewall at all, only a public mode: when it is on, everyone can connect to the database.

This is expected for a website on port 443. Here, it gives the internet a service that is only for administrators or for the application, such as SSH (22), a database, or every port.

Automated tools scan the whole internet for these ports all the time. An attacker can:

- Try passwords and stolen credentials, without any limit from the network.
- Use a vulnerability of the service as soon as it is published.
- Read and change all the data, when the service has no password or a weak one.

The following configurations open SSH and the database to the whole internet:

=== "Terraform"

	```hcl
	resource "aws_lightsail_instance_public_ports" "shop" {
	  instance_name = aws_lightsail_instance.shop.name

	  port_info {
	    protocol  = "tcp"
	    from_port = 443
	    to_port   = 443
	  }

	  port_info {
	    protocol  = "tcp"
	    from_port = 22
	    to_port   = 22
	  }
	}

	resource "aws_lightsail_database" "shop" {
	  relational_database_name = "shop"
	  availability_zone        = "eu-west-1a"
	  master_database_name     = "shop"
	  master_username          = "shop"
	  master_password          = var.database_password
	  blueprint_id             = "postgres_17"
	  bundle_id                = "micro_2_0"
	  publicly_accessible      = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Shop:
	    Type: AWS::Lightsail::Instance
	    Properties:
	      InstanceName: shop
	      BlueprintId: debian_12
	      BundleId: small_3_0
	      Networking:
	        Ports:
	          - Protocol: tcp
	            FromPort: 443
	            ToPort: 443
	          - Protocol: tcp
	            FromPort: 22
	            ToPort: 22
	  ShopDatabase:
	    Type: AWS::Lightsail::Database
	    Properties:
	      RelationalDatabaseName: shop
	      RelationalDatabaseBlueprintId: postgres_17
	      RelationalDatabaseBundleId: micro_2_0
	      MasterDatabaseName: shop
	      MasterUsername: shop
	      PubliclyAccessible: true
	```
