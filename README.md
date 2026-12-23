# AWS-Inventory-Management-System
Serverless Inventory Management System Using AWS Lambda, Dynamo DB, SNS# Serverless Inventory Management System

## Project Overview

The Serverless Inventory Management System is an AWS cloud-based project developed to manage product inventory, track stock quantities, process sales, and send low-stock notifications automatically.

This project uses AWS Lambda, Amazon DynamoDB, and Amazon SNS to build a scalable and event-driven serverless application without managing physical servers.

## AWS Services Used

- **AWS Lambda** – Executes Python code to manage inventory and sales.
- **Amazon DynamoDB** – Stores and retrieves product and stock details.
- **Amazon SNS** – Sends notifications when inventory reaches a low-stock threshold.
- **AWS IAM** – Manages permissions between AWS services.
- **Amazon CloudWatch** – Monitors Lambda execution and application logs.

## Technologies Used

- Python
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- AWS IAM
- Boto3 SDK

## Project Architecture

```text
       User / Test Event
               |
               v
          AWS Lambda
               |
               v
       Amazon DynamoDB
               |
        Check Stock Level
               |
        Low Stock Detected?
               |
              Yes
               |
               v
           Amazon SNS
               |
               v
        Email Notification
```

## Project Features

- Add new products to inventory.
- Retrieve existing product details.
- Track available stock quantities.
- Process product sales.
- Automatically update inventory after a sale.
- Prevent sales when stock is insufficient.
- Detect low-stock products.
- Send automatic email notifications using Amazon SNS.
- Monitor execution through CloudWatch logs.

## Project Workflow

1. The user submits an inventory or sales request.
2. AWS Lambda receives and processes the request.
3. Lambda retrieves product information from DynamoDB.
4. The available stock quantity is validated.
5. If sufficient stock is available, the sale is processed.
6. DynamoDB is updated with the remaining stock.
7. Lambda checks the low-stock threshold.
8. If stock is below the threshold, Amazon SNS sends a notification.

## Project Folder Structure

```text
Serverless-Inventory-Management/
│
├── lambda_function.py
├── README.md
├── test_events/
│   ├── add_product.json
│   └── sell_product.json
│
└── screenshots/
    ├── lambda.png
    ├── dynamodb.png
    └── sns.png
```

## Sample Test Event

### Sell Product

```json
{
  "action": "sell",
  "product_id": "P101",
  "quantity": 5
}
```

### Sample Response

```json
{
  "status": "Success",
  "message": "Product sold successfully",
  "product_id": "P101",
  "remaining_stock": 10
}
```

## AWS Configuration

### 1. DynamoDB

- Create a DynamoDB table.
- Configure a unique product ID as the partition key.
- Store product details and stock quantities.

### 2. Amazon SNS

- Create an SNS topic.
- Configure an email subscription.
- Confirm the email subscription.
- Configure low-stock notifications.

### 3. AWS Lambda

- Create a Lambda function using Python.
- Add the inventory management code.
- Configure the DynamoDB table name and SNS topic ARN.
- Configure the required IAM permissions.
- Test the function using JSON test events.

## IAM Permissions

The Lambda execution role requires appropriate permissions to:

- Read and update DynamoDB items.
- Publish messages to Amazon SNS.
- Write execution logs to CloudWatch.

## Testing Scenarios

| Test Scenario | Expected Result |
|---|---|
| Add product | Product stored successfully |
| Sell product | Stock quantity reduced |
| Insufficient stock | Sale rejected |
| Low stock | SNS notification sent |
| Invalid product ID | Product not found |
| Invalid quantity | Request rejected |

## Project Screenshots

### AWS Lambda
Add Lambda execution screenshot here.

### Amazon DynamoDB
Add DynamoDB inventory table screenshot here.

### Amazon SNS
Add SNS notification screenshot here.

### CloudWatch
Add CloudWatch logs screenshot here.

## Advantages

- Serverless architecture.
- No server maintenance required.
- Automatic scalability.
- Cost-effective execution.
- Event-driven processing.
- Automated inventory notifications.

## Learning Outcomes

- Understanding AWS serverless architecture.
- Integrating Lambda with DynamoDB.
- Implementing SNS notifications.
- Managing IAM execution roles.
- Using Python Boto3 SDK.
- Handling JSON events.
- Monitoring applications using CloudWatch.

## Future Enhancements

- Integrate Amazon API Gateway.
- Develop a web-based inventory dashboard.
- Add user authentication using Amazon Cognito.
- Implement sales reports and analytics.
- Add automated stock replenishment.

## Conclusion

This project demonstrates how AWS serverless services can be integrated to automate inventory management, process sales, and provide real-time low-stock notifications without managing servers.
