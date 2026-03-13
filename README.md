# Serverless Load Shedding API

> Production REST API for South African load shedding schedules — deployed in `af-south-1`, costs R0 when idle.

![AWS Lambda](https://img.shields.io/badge/AWS_Lambda-Python_3.11-FF9900?style=flat-square&logo=awslambda&logoColor=white)
![DynamoDB](https://img.shields.io/badge/DynamoDB-NoSQL-4053D6?style=flat-square&logo=amazondynamodb&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-7B42BC?style=flat-square&logo=terraform&logoColor=white)
![Region](https://img.shields.io/badge/Region-af--south--1-00E5A0?style=flat-square)

Load shedding is a South African reality. This API gives developers a clean REST endpoint to query current stage and status per city — serverless, cached, and free to run.

---

## Live endpoint

```bash
curl 'https://2ralk2jzsi.execute-api.af-south-1.amazonaws.com/prod/status?area=cape-town'
```

```json
{
  "area": "cape-town",
  "stage": 2,
  "status": "Stage 2 - Moderate disruption",
  "last_updated": "2026-01-16T05:36:48.032583",
  "source": "live"
}
```

**Supported areas:** `cape-town` · `johannesburg` · `durban` · `pretoria` · `port-elizabeth`

---

## Architecture

```
Client Request
      │
      ▼
API Gateway  ──  REST endpoint
      │
      ▼
AWS Lambda  ──  Python 3.11
      │
      ├──  DynamoDB  ──  5-min TTL cache
      │
      └──  CloudWatch  ──  Logs & monitoring
```

Everything provisioned with Terraform. One `terraform apply` and it's live.

---

## Stack

| Layer | Technology |
|---|---|
| Compute | AWS Lambda (Python 3.11) |
| API | AWS API Gateway (REST) |
| Cache | AWS DynamoDB (5-min TTL) |
| Monitoring | AWS CloudWatch |
| Infrastructure | Terraform |
| Region | af-south-1 (Cape Town) |

---

## Deploy it yourself

**Prerequisites:** AWS CLI configured, Terraform v1.0+, Python 3.11

```bash
# Initialize
terraform init

# Review
terraform plan

# Deploy
terraform apply
```

```bash
# Tear down
terraform destroy
```

---

## Project structure

```
.
├── lambda/
│   ├── lambda_function.py    # Lambda handler
│   └── requirements.txt
├── main.tf                   # Terraform config
├── variables.tf
├── outputs.tf
└── README.md
```

---

## Cost

Runs entirely on AWS Free Tier.

| Service | Free allowance |
|---|---|
| Lambda | 1M requests / month |
| API Gateway | 1M requests / month (first 12 months) |
| DynamoDB | 25GB + 200M requests / month |

Estimated monthly cost for moderate usage: **R0.**

---

## What's next

- [ ] Integrate with EskomSePush for real live data
- [ ] Add API key authentication
- [ ] Rate limiting
- [ ] CloudWatch dashboards
- [ ] CI/CD pipeline

---

## Author

**Alphiosjunior Iviwe Ngqele** — Computer Engineering graduate, CPUT 2025.

[GitHub](https://github.com/alphiosjunior) · [ngqeleiviwe@gmail.com](mailto:ngqeleiviwe@gmail.com)

---

MIT License
