**Use the private access mode.** The web server then only has an address in your virtual network, and the administrators reach it with a VPN or through a machine of this network:

=== "Terraform"

	```hcl
	resource "aws_mwaa_environment" "orders" {
	  name                  = "orders"
	  dag_s3_path           = "dags/"
	  execution_role_arn    = aws_iam_role.airflow.arn
	  source_bucket_arn     = aws_s3_bucket.airflow.arn
	  webserver_access_mode = "PRIVATE_ONLY"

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
	      WebserverAccessMode: PRIVATE_ONLY
	      NetworkConfiguration:
	        SecurityGroupIds:
	          - !Ref AirflowSecurityGroup
	        SubnetIds:
	          - !Ref PrivateSubnetA
	          - !Ref PrivateSubnetB
	```

- The private mode needs the Python packages of the jobs as wheel files in the bucket of the environment. Prepare them before the change.
- When the web server must stay public, give the action `airflow:CreateWebLoginToken` only to the people who need it, for one environment and one Airflow role, and ask them for a second factor.
- Give the execution role of the environment only the rights that the jobs need, and keep the passwords in AWS Secrets Manager.
- Update Airflow quickly when a new version corrects a vulnerability.
