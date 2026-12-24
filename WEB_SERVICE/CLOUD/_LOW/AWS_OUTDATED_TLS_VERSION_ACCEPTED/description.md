**TLS 1.0 and 1.1** protect a connection with algorithms that are now too weak, such as MD5 and SHA-1. The IETF declared both versions obsolete in 2021, and the browsers no longer use them. SSL 3.0 is older and completely broken. An attacker who can intercept the traffic of an old client can use these weaknesses to read a part of its data.

A client and a server choose the newest version that they both know, so a recent client is not in danger. The entry point still accepts the old versions for the others, and standards such as PCI DSS ask for strong versions only.

The default values are not always safe. A listener of a load balancer that does not name a security policy receives `ELBSecurityPolicy-2016-08`, unless it is created in the console. This policy accepts TLS 1.0. In the same way, a CloudFront distribution with your own certificate accepts TLS 1.0 when the code does not give a minimum version.

The following configurations accept TLS 1.0 and 1.1:

=== "Terraform"

	```hcl
	resource "aws_lb_listener" "https" {
	  load_balancer_arn = aws_lb.shop.arn
	  port              = 443
	  protocol          = "HTTPS"
	  ssl_policy        = "ELBSecurityPolicy-2016-08"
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
	      SslPolicy: ELBSecurityPolicy-2016-08
	      Certificates:
	        - CertificateArn: !Ref ShopCertificate
	      DefaultActions:
	        - Type: forward
	          TargetGroupArn: !Ref ShopTargets
	```
