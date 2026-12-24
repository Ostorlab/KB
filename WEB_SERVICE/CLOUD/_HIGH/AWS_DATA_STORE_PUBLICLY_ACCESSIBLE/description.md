The service is configured as **publicly accessible**. AWS then gives it an address that is reachable from the internet. This setting exists on several managed services that hold or move data, such as Redshift, Neptune, Amazon MQ, Amazon MSK, Timestream and the instances of the Database Migration Service.

After this, only the security group and the authentication of the service protect the data. If the security group is too open, now or after a later change, anyone can try passwords, use leaked credentials, or exploit a vulnerability of the service. A success gives access to the reports, the messages or the copies of databases that pass through it.

The following configurations give a public address to a data warehouse:

=== "Terraform"

	```hcl
	resource "aws_redshift_cluster" "reports" {
	  cluster_identifier     = "reports"
	  node_type              = "ra3.large"
	  master_username        = "reports_admin"
	  manage_master_password = true
	  publicly_accessible    = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Reports:
	    Type: AWS::Redshift::Cluster
	    Properties:
	      ClusterIdentifier: reports
	      ClusterType: single-node
	      NodeType: ra3.large
	      DBName: reports
	      MasterUsername: reports_admin
	      ManageMasterPassword: true
	      PubliclyAccessible: true
	```
