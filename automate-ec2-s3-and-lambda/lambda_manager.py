import boto3
from botocore.exceptions import ClientError
import zipfile
import os
import time, json

class LambdaManager:
    def __init__(self, region_name="us-east-1"):
        self.lambda_client = boto3.client("lambda", region_name = region_name)
        self.iam_client = boto3.client("iam", region_name = region_name)

    def _create_deployment_package(self, code_path, zip_name="lambda_function.zip"):
            """
            Zip the Lambda function into a Deployment Package.
            """
            with zipfile.ZipFile(zip_name, "w") as zf:
                zf.write(code_path, os.path.basename(code_path))
                print(f"Deployment package built Successfully")
            return zip_name
        
    def _get_or_create_role(self, role_name="LambdaBasicExecutionRole"):
            """
            Create an IAM role for Lambda if not exists.
            """
            assume_role_policy = {
                "Version": "2012-10-17",
                "Statement": [
                    {
                        "Effect": "Allow",
                        "Principal": {"Service": "lambda.amazonaws.com"},
                        "Action": "sts:AssumeRole"
                    }
                ]
            }
            try:
                role = self.iam_client.get_role(RoleName = role_name)
                print(f"Getting the IAM role for Lambda....")
                return role["Role"]["Arn"]
            except self.iam_client.exceptions.NoSuchEntityException as e:
                print(f"Creating the IAM role : {role_name}....")

                role = self.iam_client.create_role(
                    RoleName = role_name,
                    AssumeRolePolicyDocument = json.dumps(assume_role_policy) 
                )

                self.iam_client.attach_role_policy(
                    RoleName = role_name,
                    PolicyArn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
                )
                print(f"Waiting for the IAM role Propagation...")
                time.sleep(10)
                return role["Role"]["Arn"]

    def create_lambda(self, function_name, code_path, handler_name="lambda_function.lambda_handler", runtime = "python3.9"):        
            """
            Create the Hello From Lambda function
            """
            try:
                zip_file = self._create_deployment_package(code_path)
                role_arn = self._get_or_create_role()

                with open(zip_file, "rb") as f:
                    zip_bytes = f.read()

                response = self.lambda_client.create_function(
                    FunctionName = function_name,
                    Code = {"ZipFile": zip_bytes},
                    Runtime = runtime,
                    Role = role_arn,
                    Handler =handler_name,
                    Timeout = 15,
                    MemorySize = 128, 
                )
                print(f"Lambda function {function_name} created Successfully.")
                return response["FunctionArn"]
            except ClientError as e:
                print(f"Failed to create the lambda function. Error: {e}")

    def list_lambdas(self):
            """
            List all Lambda functions
            """

            try:
                response = self.lambda_client.list_functions()
                lambdas = response.get("Functions",[])
                return [
                    {
                    "Name": fn["FunctionName"],
                    "Runtime": fn["Runtime"],
                    "Arn": fn["FunctionArn"]
                    }
                    for fn in lambdas
                ]
            except ClientError as e:
                print(f"Failed to list Lambda Functions. Error: {e}")
                return []
            
    def delete_lambda(self, function_name):
            """
            Delete a Lambda Function
            """
            try:
                self.lambda_client.delete_function(FunctionName = function_name)
                print(f"Lambda function: {function_name} deleted Successfully.")
            except ClientError as e:
                print(f"Failed to delete Lambda Function. Error: {e}")
                
            
            
