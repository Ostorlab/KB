Apache Airflow runs the scheduled jobs of a company, often with passwords for its databases and with a powerful AWS role. This environment of Amazon Managed Workflows for Apache Airflow (MWAA) puts **the web server of Airflow on the internet**. The default is a web server that only the private network reaches.

The web server still asks for an AWS identity that may use it, so this setting does not give access by itself. But the network protection is missing, and there is no list of addresses to limit the clients. An attacker can:

- Use stolen AWS credentials from anywhere, without entering your network first, to start jobs and to read their logs and their connections.
- Use a vulnerability of Airflow or of one of its plugins as soon as it is published.

The following configurations put the web server on the internet. The mode `PUBLIC_AND_PRIVATE` does it too:

=== "Terraform"

	```hcl
	resource "aws_mwaa_environment" "orders" {
	  name                  = "orders"
	  dag_s3_path           = "dags/"
	  execution_role_arn    = aws_iam_role.airflow.arn
	  source_bucket_arn     = aws_s3_bucket.airflow.arn
	  webserver_access_mode = "PUBLIC_ONLY"

	  network_configuration {
	    security_group_ids = [aws_security_group.airflow.id]
	    subnet_ids         = aws_subnet.private[*].id
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Orders:
	    Type: AWS::MWAA::Environment
	    Properties:
	      Name: orders
	      DagS3Path: dags/
	      ExecutionRoleArn: !GetAtt AirflowRole.Arn
	      SourceBucketArn: !GetAtt AirflowBucket.Arn
	      WebserverAccessMode: PUBLIC_ONLY
	      NetworkConfiguration:
	        SecurityGroupIds:
	          - !Ref AirflowSecurityGroup
	        SubnetIds:
	          - !Ref PrivateSubnetA
	          - !Ref PrivateSubnetB
	```
