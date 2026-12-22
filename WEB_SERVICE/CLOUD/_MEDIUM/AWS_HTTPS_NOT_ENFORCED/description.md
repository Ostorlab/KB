A public load balancer, or a CloudFront distribution, serves the application over HTTP. HTTP has no encryption. Anyone between the visitor and AWS can read the requests and the answers, for example the owner of a public Wi-Fi network. They see the passwords and the session cookies, and they can also change the pages before the visitor receives them.

The problem exists even when the application also answers over HTTPS. A visitor who types the name of the site, or who follows an old link, can start with HTTP, and an attacker keeps them there. The entry point must therefore redirect HTTP requests to HTTPS and do nothing else with them.

In CloudFront, the policy `allow-all` accepts both protocols. In a load balancer, it is an HTTP listener that forwards the requests to the application.

The following configurations forward HTTP requests to the application:

=== "Terraform"

	```hcl
	resource "aws_lb" "shop" {
	  name            = "shop"
	  subnets         = var.public_subnet_ids
	  security_groups = [aws_security_group.shop.id]
	}

	resource "aws_lb_listener" "http" {
	  load_balancer_arn = aws_lb.shop.arn
	  port              = 80
	  protocol          = "HTTP"

	  default_action {
	    type             = "forward"
	    target_group_arn = aws_lb_target_group.shop.arn
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Shop:
	    Type: AWS::ElasticLoadBalancingV2::LoadBalancer
	    Properties:
	      Name: shop
	      Scheme: internet-facing
	      Subnets: !Ref PublicSubnetIds

	  HttpListener:
	    Type: AWS::ElasticLoadBalancingV2::Listener
	    Properties:
	      LoadBalancerArn: !Ref Shop
	      Port: 80
	      Protocol: HTTP
	      DefaultActions:
	        - Type: forward
	          TargetGroupArn: !Ref ShopTargets
	```
