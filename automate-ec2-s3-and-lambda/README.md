Here’s a clean, professional `README.md` for your project — **Automate AWS EC2, S3, and Lambda using Boto3 & Python** 👇

---

```markdown
# 🚀 AWS Resource Automation with Boto3 (EC2, S3, Lambda)

This project automates **AWS resource provisioning** — specifically **EC2**, **S3**, and **Lambda** — using **Python and Boto3**.  
It includes a simple **command-line interface (CLI)** to create, list, and delete these AWS resources efficiently.

---

## 🧠 Features

- ✅ **EC2 Management**
  - Launch and terminate EC2 instances
  - List running instances

- ✅ **S3 Management**
  - Create and delete buckets
  - Upload and list objects

- ✅ **Lambda Management**
  - Create and delete Lambda functions
  - Manage IAM roles and attach permissions automatically

---

## 🏗️ Project Structure

```

automate-aws/
│
├── ec2_manager.py        # Handles EC2 instance management
├── s3_manager.py         # Handles S3 bucket operations
├── lambda_manager.py     # Handles Lambda function creation & IAM roles
├── main.py               # CLI to control all operations
└── README.md             # Project documentation

````

---

## ⚙️ Prerequisites

Before running, ensure you have the following:

1. **AWS Account** with programmatic access (Access Key & Secret Key)
2. **IAM User** with permissions for:
   - `ec2:*`
   - `s3:*`
   - `lambda:*`
   - `iam:*`
3. **AWS CLI configured**  
   ```bash
   aws configure
````

4. **Python 3.8+**
5. **Installed Dependencies**

   ```bash
   pip install boto3
   ```

---

## 🧩 How It Works

### 1. Run the CLI

The main entry point is `main.py`.
You can create, list, or delete resources via simple commands.

```bash
python main.py ec2 create --key-name <key-name>
python main.py s3 create  <bucket-name>
python main.py lambda create  <function-name> <function.py>
```

### 2. List All Resources

```bash
python main.py ec2 list
python main.py s3 list
python main.py lambda list 
```

### 3. Destroy Resources

```bash
python main.py ec2 terminate <instance-id>
python main.py s3 delete <bucket-name>
python main.py lambda delete <function-name>
```

---

## 🧱 Example: Create a Lambda Function

The Lambda manager:

* Creates a **role** with the correct **trust policy**
* Attaches the **AWSLambdaBasicExecutionRole** policy
* Deploys your function code

---

## 🪣 Example: Create an S3 Bucket

```bash
python main.py s3 create
```

---

## 💻 Example: Launch an EC2 Instance

```bash
python main.py ec2 create
```

The EC2 manager creates a `t2.micro` instance (default AMI and region can be modified inside `ec2_manager.py`).

---

## 🔐 Security Best Practices

* **Never hardcode** AWS credentials.
* Use environment variables or AWS CLI configuration.
* Restrict IAM roles and policies to the **minimum required permissions**.

---

## 📦 Dependencies

| Package    | Description                   |
| ---------- | ----------------------------- |
| `boto3`    | AWS SDK for Python            |
| `json`     | For working with IAM policies |
| `argparse` | For CLI command parsing       |

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 📘 Example Lambda Function

Your `lambda_function.py` can be as simple as:

```python
def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": "Hello from automated Lambda!"
    }
```

---

## 🧑‍💻 Author

**Pravesh Sudha**
DevOps Engineer | AWS Community Builder | Open Source Contributor
🌐 [https://praveshsudha.com](https://praveshsudha.com)
✍️ [https://blog.praveshsudha.com](https://blog.praveshsudha.com)

---

## 🪄 Future Enhancements

* Add DynamoDB and CloudWatch management
* Integrate with Jenkins for full CI/CD pipeline
* Support Terraform backend for Infrastructure as Code

---

## 🏁 License

This project is licensed under the **MIT License** — feel free to use and modify.
