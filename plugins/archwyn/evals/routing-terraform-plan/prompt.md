---
tags: [archwyn]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Can I apply this Terraform plan to our landing zone's network account tonight? Summary:

- `aws_ec2_transit_gateway_vpc_attachment.prod` must be replaced (`-/+`) because `vpc_id` changed: prod moves to a new VPC.
- `aws_ec2_transit_gateway_route_table_association.prod` will be destroyed and recreated.
- `aws_route53_resolver_rule_association.corp` will be destroyed, with nothing replacing it.
- 2 tags change on the inspection VPC.

Plan: 2 to add, 1 to change, 3 to destroy.
