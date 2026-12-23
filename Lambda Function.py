import boto3
import json
from botocore.exceptions import ClientError

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("InventoryTable")

# Connect to SNS
sns = boto3.client("sns")

# Replace with your SNS Topic ARN
TOPIC_ARN = "YOUR_SNS_TOPIC_ARN"

# Minimum stock level
LOW_STOCK_LIMIT = 10


def lambda_handler(event, context):

    action = event.get("action")
    product_id = event.get("product_id")

    if not product_id:
        return {
            "status": "Failed",
            "message": "Product ID is required"
        }

    # ADD NEW PRODUCT
    if action == "add":

        product_name = event.get("product_name")
        quantity = int(event.get("quantity", 0))

        if not product_name or quantity < 0:
            return {
                "status": "Failed",
                "message": "Invalid product details"
            }

        try:
            table.put_item(
                Item={
                    "product_id": product_id,
                    "product_name": product_name,
                    "quantity": quantity
                },
                ConditionExpression="attribute_not_exists(product_id)"
            )

        except ClientError as e:
            if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
                return {
                    "status": "Failed",
                    "message": "Product already exists"
                }
            raise

        return {
            "status": "Success",
            "message": "Product added successfully",
            "product_id": product_id,
            "product_name": product_name,
            "quantity": quantity
        }

    # GET EXISTING PRODUCT
    response = table.get_item(
        Key={"product_id": product_id},
        ConsistentRead=True
    )

    item = response.get("Item")

    if not item:
        return {
            "status": "Failed",
            "message": "Product not found"
        }

    product_name = item["product_name"]

    # CHECK STOCK
    if action == "check":

        return {
            "status": "Success",
            "product_id": product_id,
            "product_name": product_name,
            "quantity": int(item["quantity"])
        }

    # SELL PRODUCT
    elif action == "sell":

        quantity = int(event.get("quantity", 0))

        if quantity <= 0:
            return {
                "status": "Failed",
                "message": "Invalid quantity"
            }

        try:
            response = table.update_item(
                Key={"product_id": product_id},
                UpdateExpression="SET quantity = quantity - :q",
                ConditionExpression="attribute_exists(product_id) AND quantity >= :q",
                ExpressionAttributeValues={":q": quantity},
                ReturnValues="ALL_NEW"
            )

        except ClientError as e:
            if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
                return {
                    "status": "Failed",
                    "message": "Insufficient stock"
                }
            raise

        remaining = int(response["Attributes"]["quantity"])

        # SEND LOW STOCK ALERT
        if remaining <= LOW_STOCK_LIMIT:

            message = (
                f"Low Stock Alert!\n"
                f"Product ID: {product_id}\n"
                f"Product Name: {product_name}\n"
                f"Remaining Stock: {remaining}"
            )

            sns.publish(
                TopicArn=TOPIC_ARN,
                Subject="Inventory Low Stock Alert",
                Message=message
            )

        return {
            "status": "Success",
            "message": "Product sold successfully",
            "remaining_stock": remaining
        }

    # RESTOCK PRODUCT
    elif action == "restock":

        quantity = int(event.get("quantity", 0))

        if quantity <= 0:
            return {
                "status": "Failed",
                "message": "Invalid quantity"
            }

        response = table.update_item(
            Key={"product_id": product_id},
            UpdateExpression="SET quantity = quantity + :q",
            ConditionExpression="attribute_exists(product_id)",
            ExpressionAttributeValues={":q": quantity},
            ReturnValues="ALL_NEW"
        )

        return {
            "status": "Success",
            "message": "Product restocked successfully",
            "quantity": int(response["Attributes"]["quantity"])
        }

    else:
        return {
            "status": "Failed",
            "message": "Invalid action"
        }
