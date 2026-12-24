Redirect the HTTP requests to an HTTPS listener:

=== "Terraform"

	```hcl
	resource "aws_lb_listener" "http" {
	  load_balancer_arn = aws_lb.shop.arn
	  port              = 80
	  protocol          = "HTTP"

	  default_action {
	    type = "redirect"

	    redirect {
	      port        = "443"
	      protocol    = "HTTPS"
	      status_code = "HTTP_301"
	    }
	  }
	}

	resource "aws_lb_listener" "https" {
	  load_balancer_arn = aws_lb.shop.arn
	  port              = 443
	  protocol          = "HTTPS"
	  ssl_policy        = "ELBSecurityPolicy-TLS13-1-2-Res-2021-06"
	  certificate_arn   = aws_acm_certificate_validation.shop.certificate_arn

	  default_action {
	    type             = "forward"
	    target_group_arn = aws_lb_target_group.shop.arn
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  HttpListener:
	    Type: AWS::ElasticLoadBalancingV2::Listener
	    Properties:
	      LoadBalancerArn: !Ref Shop
	      Port: 80
	      Protocol: HTTP
	      DefaultActions:
	        - Type: redirect
	          RedirectConfig:
	            Port: "443"
	            Protocol: HTTPS
	            StatusCode: HTTP_301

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

- In CloudFront, set `viewer_protocol_policy` to `redirect-to-https`. For an API, use `https-only`, because a client can send its token before it follows the redirection.
- A Classic Load Balancer cannot redirect. Add an HTTPS listener and let the application redirect, or replace it with an Application Load Balancer.
- Send the header `Strict-Transport-Security` with the HTTPS answers. After the first HTTPS visit, the browser uses HTTPS for every request to the site. To protect the first visit as well, add the domain to the HSTS preload list of the browsers.
- Mark the session cookies as `Secure`, so the browsers never send them over HTTP.
