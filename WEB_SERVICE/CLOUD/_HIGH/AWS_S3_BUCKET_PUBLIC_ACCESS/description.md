An S3 bucket becomes **public** when its policy allows the principal `*`, or when its access control list (ACL) uses a public value such as `public-read` or `public-read-write`. Anyone on the internet can then use the permission, without an AWS account.

Depending on the permission, an attacker can:

- Read the files of the bucket, such as backups, logs, exports or documents of customers.
- List the files, which makes it easy to find the interesting ones.
- Upload or replace files. If the bucket serves the scripts of a website, the attacker can then run code in the browser of its visitors.

New buckets are protected by default. Since April 2023, S3 turns on Block Public Access and disables the ACLs for every new bucket. A public policy or ACL has an effect only when these protections are removed, which the configurations below also do. An older bucket may never have had them.

The following configurations make the files of a bucket public:

=== "Terraform"

	```hcl
	resource "aws_s3_bucket" "exports" {
	  bucket = "example-exports"
	}

	resource "aws_s3_bucket_public_access_block" "exports" {
	  bucket                  = aws_s3_bucket.exports.id
	  block_public_policy     = false
	  restrict_public_buckets = false
	}

	resource "aws_s3_bucket_policy" "exports" {
	  bucket = aws_s3_bucket.exports.id
	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Principal = "*"
	      Action    = "s3:GetObject"
	      Resource  = "${aws_s3_bucket.exports.arn}/*"
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Exports:
	    Type: AWS::S3::Bucket
	    Properties:
	      BucketName: example-exports
	      PublicAccessBlockConfiguration:
	        BlockPublicPolicy: false
	        RestrictPublicBuckets: false

	  ExportsPolicy:
	    Type: AWS::S3::BucketPolicy
	    Properties:
	      Bucket: !Ref Exports
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Principal: "*"
	            Action: s3:GetObject
	            Resource: !Sub "${Exports.Arn}/*"
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.s3_bucket:
	        name: example-exports
	        public_access:
	          block_public_policy: false
	          restrict_public_buckets: false
	        policy:
	          Version: "2012-10-17"
	          Statement:
	            - Effect: Allow
	              Principal: "*"
	              Action: s3:GetObject
	              Resource: arn:aws:s3:::example-exports/*
	```
