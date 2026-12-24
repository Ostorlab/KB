Remove the public policy or ACL, and turn on the four protections of Block Public Access. Then give access to the identities that need it:

=== "Terraform"

	```hcl
	resource "aws_s3_bucket" "exports" {
	  bucket = "example-exports"
	}

	resource "aws_s3_bucket_public_access_block" "exports" {
	  bucket                  = aws_s3_bucket.exports.id
	  block_public_acls       = true
	  ignore_public_acls      = true
	  block_public_policy     = true
	  restrict_public_buckets = true
	}

	resource "aws_s3_bucket_policy" "exports" {
	  bucket = aws_s3_bucket.exports.id
	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Principal = { AWS = "arn:aws:iam::111122223333:role/export-reader" }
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
	        BlockPublicAcls: true
	        IgnorePublicAcls: true
	        BlockPublicPolicy: true
	        RestrictPublicBuckets: true

	  ExportsPolicy:
	    Type: AWS::S3::BucketPolicy
	    Properties:
	      Bucket: !Ref Exports
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Principal:
	              AWS: arn:aws:iam::111122223333:role/export-reader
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
	          block_public_acls: true
	          ignore_public_acls: true
	          block_public_policy: true
	          restrict_public_buckets: true
	        policy:
	          Version: "2012-10-17"
	          Statement:
	            - Effect: Allow
	              Principal:
	                AWS: arn:aws:iam::111122223333:role/export-reader
	              Action: s3:GetObject
	              Resource: arn:aws:s3:::example-exports/*
	```

- To publish the files of a website, keep the bucket private and serve them with CloudFront and an origin access control. Only the CloudFront distribution can then read the bucket.
- To share one file for a short time, use a presigned URL.
- When a bucket must stay public, use a dedicated bucket that contains only public files, allow only `s3:GetObject`, and never allow listing or writing.
- If the bucket contained private data, treat this data as exposed: check the access logs, and rotate the credentials that the files contained.
