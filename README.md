# Serverless Load Shedding API

A production-ready serverless REST API built with AWS Lambda, API Gateway, and DynamoDB that provides real-time load shedding information for South African cities.

## 🏗️ Architecture

- **AWS Lambda** - Serverless compute (Python 3.11)
- **API Gateway** - REST API endpoint
- **DynamoDB** - NoSQL database for caching
- **Terraform** - Infrastructure as Code
- **CloudWatch** - Logging and monitoring

## 🚀 Features

- ✅ Serverless architecture (pay per use, R0 when idle)
- ✅ Smart caching (5-minute TTL to reduce API calls)
- ✅ Sub-second response times
- ✅ 100% Infrastructure as Code with Terraform
- ✅ Production-ready error handling
- ✅ CORS enabled for web integration

## 📊 Live Demo

**API Endpoint:** `https://2ralk2jzsi.execute-api.af-south-1.amazonaws.com/prod/status`

### Example Request

```bash
curl 'https://2ralk2jzsi.execute-api.af-south-1.amazonaws.com/prod/status?area=cape-town'
```

### Example Response

```json
{
  "area": "cape-town",
  "stage": 2,
  "status": "Stage 2 - Moderate disruption",
  "last_updated": "2026-01-16T05:36:48.032583",
  "source": "live"
}
```

### Supported Cities

- Cape Town: `?area=cape-town`
- Johannesburg: `?area=johannesburg`
- Durban: `?area=durban`
- Pretoria: `?area=pretoria`
- Port Elizabeth: `?area=port-elizabeth`

## 🛠️ Technologies

- **Language:** Python 3.11
- **Cloud:** AWS (Lambda, API Gateway, DynamoDB, CloudWatch, IAM)
- **IaC:** Terraform
- **Libraries:** boto3, requests

## 📦 Project Structure

```
.
├── lambda/
│   ├── lambda_function.py    # Lambda handler code
│   └── requirements.txt      # Python dependencies
├── main.tf                   # Main Terraform configuration
├── variables.tf              # Terraform variables
├── outputs.tf                # Terraform outputs
└── README.md                 # This file
```

## 🚀 Deployment

### Prerequisites

- AWS CLI configured with credentials
- Terraform installed (>= 1.0)
- Python 3.11

### Deploy

```bash
# Initialize Terraform
terraform init

# Review changes
terraform plan

# Deploy infrastructure
terraform apply
```

### Cleanup

```bash
terraform destroy
```

## 💰 Cost Optimization

This project uses AWS Free Tier:

- **Lambda:** 1M requests/month FREE
- **API Gateway:** 1M requests/month FREE (first 12 months)
- **DynamoDB:** 25GB storage + 200M requests/month FREE

**Estimated cost:** R0/month for moderate usage

## 🎯 Key Learnings

- Serverless architecture patterns
- API design and caching strategies
- Infrastructure as Code with Terraform
- AWS services integration (Lambda, API Gateway, DynamoDB)
- Cost-effective cloud solutions

## 📈 Potential Improvements

- [ ] Integrate with real load shedding API (e.g., EskomSePush)
- [ ] Add authentication (API keys)
- [ ] Implement rate limiting
- [ ] Add more comprehensive error handling
- [ ] Create CloudWatch dashboards for monitoring
- [ ] Add CI/CD pipeline

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Alphiosjunior Ngqele**

- GitHub: [@alphiosjunior](https://github.com/alphiosjunior)
- Email: ngqeleiviwe@gmail.com
