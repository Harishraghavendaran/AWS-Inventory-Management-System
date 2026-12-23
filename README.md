# AWS-Inventory-Management-System
Serverless Inventory Management System Using AWS Lambda, Dynamo DB, SNS# Serverless Inventory Management System

## 📌 Project Overview

The Serverless Inventory Management System is an AWS cloud-based project designed to manage product inventory, track stock quantities, process sales, and automatically send low-stock email alerts.

Whenever a product's stock falls below the predefined threshold, AWS Lambda detects the low-stock condition and uses Amazon SNS to send an email notification to the inventory administrator.

This project helps prevent unexpected stock shortages without requiring manual inventory monitoring.

## ☁️ AWS Services Used

| AWS Service | Purpose |
|---|---|
| AWS Lambda | Executes inventory management operations |
| Amazon DynamoDB | Stores product details and stock quantities |
| Amazon SNS | Sends automatic low-stock email alerts |
| AWS IAM | Manages permissions between AWS services |
| Amazon CloudWatch | Monitors Lambda execution and logs |


## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[User Test Event] --> B[AWS Lambda]
    B --> C[Amazon DynamoDB]
    C --> D[Check Stock Quantity]
    D --> E{Stock Below Threshold?}
    E -->|Yes| F[Amazon SNS]
    F --> G[Low Stock Email Alert]
    E -->|No| H[Return Success Response]
```

## ✨ Project Features

- Add new products to inventory.
- Check existing product details.
- Track available stock quantities.
- Sell products and update stock automatically.
- Restock existing products.
- Validate product quantities.
- Prevent sales when stock is insufficient.
- Automatically detect low-stock products.
- Send low-stock alerts through email.
- Monitor Lambda execution using CloudWatch.


## ⚙️ Project Workflow

1. The user submits an inventory request through a JSON test event.
2. AWS Lambda receives the request.
3. Lambda retrieves product details from DynamoDB.
4. Lambda performs the requested inventory operation.
5. DynamoDB updates the product stock quantity.
6. Lambda checks the remaining stock against the predefined threshold.
7. If the stock is low, Lambda publishes an alert to Amazon SNS.
8. Amazon SNS delivers an email notification to the subscribed administrator.


## 📧 Low-Stock Email Notification

The main feature of this project is automatic low-stock email alerting.

When the available stock falls below the configured threshold, an email notification is sent to the administrator.

### Example Email Alert

```text
Subject: Low Stock Alert!

Product ID: P1002
Product Name: Mobile
Remaining Stock: 9
```

This notification helps the administrator identify products that need to be restocked.


## 📂 Project Folder Structure

```text
Serverless-Inventory-Management/
│
├── lambda_function.py
├── README.md
│
├── test_events/
│   ├── add_product.json
│   ├── sell_product.json
│   ├── restock_product.json
│   └── check_product.json
│
└── screenshots/
    ├── lambda-restock.webp
    ├── lambda-sell.webp
    ├── dynamodb-table.webp
    ├── sns-topic.webp
    └── email-alert.webp
```


## 🧪 Testing Scenarios

| Operation | Expected Result |
|---|---|
| Add Product | Product added successfully |
| Check Product | Product details displayed |
| Sell Product | Stock quantity reduced |
| Restock Product | Stock quantity increased |
| Low Stock | Email alert received |
| Insufficient Stock | Sale rejected |
| Invalid Quantity | Request rejected |


## 📸 Project Screenshots

### 1. AWS Lambda - Sell Operation

Successfully processed the sale and updated the remaining stock.

<img width="1917" height="1077" alt="Screenshot 2026-12-22 234318" src="https://github.com/user-attachments/assets/eff89ee0-f2d3-43b0-bf73-d55fbd03d599" />


### 2. Amazon DynamoDB - Inventory Table

The inventory table stores product IDs, product names and stock quantities.

<img width="1917" height="1077" alt="Screenshot 2026-12-22 234411" src="https://github.com/user-attachments/assets/1760bd6c-c5ad-4b1d-a291-2cc62a30d6ac" />


### 3. Amazon SNS - Topic Configuration

SNS topic configured with a confirmed email subscription for low-stock notifications.

<img width="1917" height="1078" alt="Screenshot 2026-12-22 234353" src="https://github.com/user-attachments/assets/6ca9b337-9171-4265-b52e-64ffb9c2f659" />


### 4. Low-Stock Email Alert

The administrator automatically receives an email notification when the product stock falls below the configured threshold.

 <img width="1915" height="1078" alt="Screenshot 2026-12-22 234335" src="https://github.com/user-attachments/assets/f3b59054-e786-4107-a5e5-01ba3934fd78" />


 ### 5. AWS Lambda - Restock Operation

Successfully increased the product stock quantity.

<img width="1917" height="1077" alt="Screenshot 2026-12-22 234228" src="https://github.com/user-attachments/assets/0e0d52b8-4e94-4f4d-87ab-b35808fa4edb" />



## 🛠️ Technologies Used

- Python
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- AWS IAM
- Amazon CloudWatch
- Boto3 SDK
- JSON


## 🎯 Project Advantages

- Fully serverless architecture.
- No server maintenance required.
- Automatic inventory management.
- Automatic low-stock email notifications.
- Reduced manual stock monitoring.
- Scalable and cost-effective architecture.
- Real-time stock updates.


## 📚 Learning Outcomes

- AWS serverless architecture.
- Python programming with AWS Lambda.
- DynamoDB database operations.
- SNS email notification integration.
- IAM role and permission management.
- AWS Boto3 SDK integration.
- CloudWatch monitoring.
- Event-driven application development.


## 🔮 Future Enhancements

- Integrate Amazon API Gateway.
- Develop a web-based inventory dashboard.
- Implement automated stock replenishment.
- Add sales reports and analytics.
- Implement user authentication.


## 🏁 Conclusion

This project demonstrates how AWS Lambda, Amazon DynamoDB and Amazon SNS can be integrated to automate inventory management.

The system tracks product stock, processes sales, updates inventory quantities and automatically sends low-stock email alerts to the administrator, helping prevent stock shortages.


**Project Type:** Serverless Cloud Computing

**Cloud Platform:** Amazon Web Services (AWS)

**Programming Language:** Python

**Project Status:** Completed
