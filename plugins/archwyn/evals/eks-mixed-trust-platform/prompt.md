---
tags: [archwyn]
max_turns: 40
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We run everything for 12 product teams on one EKS cluster in one AWS account, and we want to rebuild it properly. What we have to work with:

- Two teams handle card payments and are in PCI DSS scope.
- One team runs Python scripts that our customers upload.
- The VPC is a /22 and pods fail to get IPs at peak.
- The platform team is three people.
- Our CTO wants Istio, and one cluster per team "for isolation".
- Payments can't be down for more than 30 minutes in total during the move.

Design the target platform and how we get there.
