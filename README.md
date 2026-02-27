# 📸 Serverless Image Processing on AWS

**Serverless Image Processing on AWS** is an event-driven, scalable solution for uploading images through a simple frontend and automatically processing them with AWS Lambda. This project demonstrates best practices with Amazon API Gateway, AWS Lambda, Amazon S3, DynamoDB, and CloudWatch.

## ⭐ Features

- Static web frontend hosted on **Amazon S3**
- Image upload via **Amazon API Gateway**
- Serverless compute with **AWS Lambda**
- Event-driven processing using **S3 ObjectCreated**
- Result storage and metadata with **Amazon S3** & **DynamoDB**
- Logging and metrics via **Amazon CloudWatch**

## 📁 Project Structure
serverless-image-processing-aws/
├── docs/
│ └── architecture.png
├── src/
│ ├── upload-function/
│ ├── processor-function/
│ └── web/
├── template.yaml
├___README.md

## 🏗 Architecture Overview

![Architecture Diagram](./docs/architecture.png)

1. User opens static web UI hosted on S3.
2. UI calls API Gateway endpoint to upload images.
3. API Gateway triggers Upload Lambda.
4. Upload Lambda stores images in S3 bucket.
5. S3 triggers Processor Lambda on new object creation.
6. Processor Lambda resizes image and stores result.
7. Metadata is written to DynamoDB.
8. Logs and metrics available via CloudWatch.

## Live Frontend
http://static-frontend-aws.s3-website.us-east-2.amazonaws.com/