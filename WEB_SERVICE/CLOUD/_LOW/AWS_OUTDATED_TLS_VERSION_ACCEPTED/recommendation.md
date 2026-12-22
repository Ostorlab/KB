Name a policy that starts at TLS 1.2 and also accepts TLS 1.3:

=== "Terraform"

	```hcl
	resource "aws_lb_listener" "https" {
	  load_balancer_arn = aws_lb.shop.arn
	  port              = 443
	  protocol          = "HTTPS"
	  ssl_policy        = "ELBSecurityPolicy-TLS13-1-2-Res-2021-06"
	  certificate_arn   = aws_acm_certificate.shop.arn

	  default_action {
	    type             = "forward"
	    target_group_arn = aws_lb_target_group.shop.arn
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  HttpsListener:
	    Type: AWS::ElasticLoadBalancingV2::Listener
	    Properties:
	      LoadBalancerArn: !Ref Shop
	      Port: 443
	      Protocol: HTTPS
	      SslPolicy: ELBSecurityPolicy-TLS13-1-2-Res-2021-06
	      Certificates:
	        - CertificateArn: !Ref ShopCertificate
	      DefaultActions:
	        - Type: forward
	          TargetGroupArn: !Ref ShopTargets
	```

Before the change, look in the access logs for the clients that still use an old version. The load balancers write it in the field `ssl_protocol`, and CloudFront in the field `ssl-protocol`.

- In CloudFront, set `minimum_protocol_version` to `TLSv1.2_2021`, and remove `SSLv3` from the protocols of the origins.
- For a custom domain of API Gateway, set `security_policy` to `TLS_1_2`.
- For an OpenSearch domain, set `tls_security_policy` to `Policy-Min-TLS-1-2-PFS-2023-10`.
- For a Classic Load Balancer, use the policy `ELBSecurityPolicy-TLS-1-2-2017-01`.
