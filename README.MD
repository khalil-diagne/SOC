# AWS Serverless SOC

Mini SOC serverless construit avec AWS.

## Services utilisés
- AWS Lambda
- API Gateway
- DynamoDB
- CloudWatch
- SNS

## Fonctionnalités
- Détection IP blacklistées
- Logs sécurité
- Alertes email automatiques
- Monitoring CloudWatch

## Architecture

API Gateway → Lambda → DynamoDB → SNS → CloudWatch