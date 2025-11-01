# AWS Deployment Guide for PDF Merger API

This guide covers multiple deployment options for the PDF Merger API on AWS.

## Option 1: AWS Lambda (Serverless) - Recommended for cost efficiency

### Prerequisites
- AWS CLI configured with your credentials
- Node.js (for Serverless Framework)
- Serverless Framework installed: `npm install -g serverless`

### Steps

1. **Install Serverless plugins**
```bash
npm init -y
npm install serverless-python-requirements
```

2. **Deploy with Serverless Framework**
```bash
serverless deploy
```

3. **Get API Gateway URL**
After deployment, note the API Gateway URL from the output.

### Features
- ✅ Pay per request (cost-effective for low/medium traffic)
- ✅ Auto-scaling
- ✅ No server management
- ⚠️ 15-minute timeout limit
- ⚠️ 512MB temporary storage limit

## Option 2: AWS ECS with Fargate (Containerized)

### Prerequisites
- AWS CLI configured
- Docker installed
- ECR repository created

### Steps

1. **Build and push Docker image**
```bash
# Create ECR repository
aws ecr create-repository --repository-name hubersoftware-pdf-merger

# Get login command
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

# Build image
docker build -t hubersoftware-pdf-merger .

# Tag and push
docker tag hubersoftware-pdf-merger:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/hubersoftware-pdf-merger:latest
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/hubersoftware-pdf-merger:latest
```

2. **Create ECS Service**
- Use AWS Console or CloudFormation
- Create Application Load Balancer
- Set up ECS Cluster with Fargate
- Configure health checks

### Features
- ✅ Dedicated resources
- ✅ No timeout limits
- ✅ Better for high traffic
- ⚠️ Higher cost (always running)

## Option 3: AWS App Runner (Simplest)

### Steps

1. **Push code to GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git push origin main
```

2. **Create App Runner service**
- Use AWS Console
- Connect to GitHub repository
- Use provided Dockerfile
- Set environment variables

### Features
- ✅ Simplest deployment
- ✅ Auto-scaling
- ✅ Built-in CI/CD
- ⚠️ Limited customization

## Environment Variables

For all deployment options, set these environment variables:

```bash
FLASK_ENV=production
MAX_CONTENT_LENGTH=104857600  # 100MB
CORS_ORIGINS=https://hubersoftware.com,https://www.hubersoftware.com
```

## Custom Domain Setup

1. **Create Route 53 hosted zone** (if needed)
2. **Request SSL certificate** in AWS Certificate Manager
3. **Set up API Gateway custom domain** (for Lambda)
4. **Configure ALB listener** (for ECS)
5. **Update DNS records** to point to your API

## Monitoring

Set up CloudWatch monitoring for:
- API response times
- Error rates
- Memory/CPU usage
- Request volume

## Security

- Enable AWS WAF for DDoS protection
- Set up API throttling
- Configure VPC (for ECS)
- Enable CloudTrail for audit logs

## Cost Comparison

**Lambda (Serverless):**
- $0.20 per 1M requests + compute time
- Best for: <1000 requests/day

**ECS Fargate:**
- ~$30-50/month for 0.5 vCPU, 1GB RAM
- Best for: Consistent traffic, >1000 requests/day

**App Runner:**
- $0.064/hour + $0.08/GB-hour
- Best for: Simple deployment, moderate traffic

## Recommendation

For HuberSoftware PDF Merger:
1. **Start with Lambda** for cost efficiency
2. **Monitor usage** and performance
3. **Migrate to ECS** if you hit Lambda limits or need better performance