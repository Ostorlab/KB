**Name the addresses that may connect to each sensitive port, and keep the public mode of the database off.** The instances of the same Lightsail account and region reach the database without it:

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
	    cidrs     = ["192.0.2.0/24"]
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
	  publicly_accessible      = false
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
	            Cidrs:
	              - 192.0.2.0/24
	  ShopDatabase:
	    Type: AWS::Lightsail::Database
	    Properties:
	      RelationalDatabaseName: shop
	      RelationalDatabaseBlueprintId: postgres_17
	      RelationalDatabaseBundleId: micro_2_0
	      MasterDatabaseName: shop
	      MasterUsername: shop
	      PubliclyAccessible: false
	```

- To use only the SSH client of the Lightsail console, give the rule the alias `lightsail-connect` in `cidr_list_aliases` or `CidrListAliases`, and no range.
- In CloudFormation, the property `AccessFrom` limits nothing. Only `Cidrs`, `Ipv6Cidrs` and `CidrListAliases` do.
- An instance without any rule in the code keeps the default ones, which open SSH to every address. Write the rules for each instance.
- Check the IPv6 rules as well. A rule on `::/0` opens the port in the same way.
- If a database was public, replace its password and look for unknown accounts and connections.
