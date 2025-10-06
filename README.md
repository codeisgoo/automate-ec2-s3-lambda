# 🐍 Python for DevOps — Real-World Automation Projects

Welcome to **Python for DevOps**, a curated collection of hands-on automation projects built using **Python**, **Boto3**, **Docker**, and various **DevOps tools**.  
Each project focuses on solving real-world infrastructure, automation, and cloud challenges using Python scripts.

---

## 💡 Why This Repository

As a DevOps Engineer, mastering Python helps you:
- Automate repetitive tasks across AWS, Kubernetes, Jenkins, and more
- Build infrastructure-as-code utilities
- Write CI/CD helpers, monitoring scripts, and custom integrations

This repo documents my journey of using **Python to power DevOps workflows**, with clean, modular, and production-ready code.

---

## 🧩 Project Structure

```

python-for-devops/
│
├── automate-aws-resources/       # 🚀 Automate EC2, S3, Lambda with Boto3
│   ├── ec2_manager.py
│   ├── s3_manager.py
│   ├── lambda_manager.py
│   ├── main.py
│   └── README.md
│
├── upcoming-projects/            # Placeholder for new Python-for-DevOps ideas
│
└── README.md                     # You're here :)

```

---

## 📘 Completed Projects

### 🟢 1. [Automate AWS Resource Provisioning (EC2, S3, Lambda)](./automate-aws-resources)
A Python CLI tool that uses **Boto3** to automate AWS operations like:
- Launching & terminating EC2 instances
- Creating & managing S3 buckets
- Deploying & deleting Lambda functions  
🔹 *Tech Stack:* Python, Boto3, AWS SDK, IAM  
🔹 *Concepts Covered:* Infrastructure Automation, IAM Roles, Lambda Deployment

---

## 🚧 Upcoming Projects

These projects will be added gradually as part of this learning series:

| Project | Description | Status |
|----------|--------------|--------|
| **Jenkins Pipeline Trigger** | Python script to trigger Jenkins builds via REST API | 🔜 Planned |
| **Docker Image Cleanup Utility** | Automate cleanup of old Docker images and containers | 🔜 Planned |
| **Kubernetes Resource Monitor** | Use Python client to list and monitor cluster resources | 🔜 Planned |
| **AWS Cloud Cost Optimization Script** | Analyze EC2 & S3 usage and recommend cost-saving measures | 🔜 Planned |
| **Terraform Automation Helper** | Python wrapper for automating Terraform commands | 🔜 Planned |

---

## 🧠 Skills Demonstrated

- **Python Scripting for DevOps**
- **AWS Automation with Boto3**
- **Infrastructure as Code (IaC)**
- **Cloud Operations**
- **CI/CD Integration Concepts**

---

## ⚙️ Prerequisites

Before running any project:
1. Install Python 3.8+  
2. Install required dependencies:
   ```bash
   pip install boto3 botocore
````

3. Configure your AWS credentials:

   ```bash
   aws configure
   ```
4. Clone the repo:

   ```bash
   git clone https://github.com/Pravesh-Sudha/python-for-devops.git
   cd python-for-devops
   ```

---

## 💻 Run Example Project

To run the AWS automation CLI:

```bash
cd automate-ec2-s3-and-lambda
python main.py s3 create <bucket-name>
```

---

## ✨ Learning Goals

Through these projects, I aim to:

* Strengthen **Python automation** for DevOps
* Build a **portfolio** of practical DevOps utilities
* Help other DevOps beginners learn Python through examples
* Integrate these automations with **Jenkins**, **GitHub Actions**, and **Kubernetes**

---

## 📚 Tech Stack

| Category         | Tools / Libraries                |
| ---------------- | -------------------------------- |
| Language         | Python                           |
| Cloud SDK        | Boto3                            |
| Version Control  | Git, GitHub                      |
| DevOps Tools     | AWS, Docker, Jenkins, Kubernetes |
| Infrastructure   | EC2, S3, Lambda, IAM             |
| Future Additions | Terraform, ArgoCD, EKS           |

---

## 🧑‍💻 Author

**Pravesh Sudha**
DevOps Engineer | AWS Community Builder | Open Source Contributor
🌐 [https://praveshsudha.com](https://praveshsudha.com)
📝 [https://blog.praveshsudha.com](https://blog.praveshsudha.com)
🐦 [https://twitter.com/praveshstwt](https://x.com/praveshstwt)
💼 [https://linkedin.com/in/pravesh-sudha](https://linkedin.com/in/pravesh-sudha)

---

## 🪄 Contributing

This is a personal learning repository, but contributions are always welcome.
If you’d like to:

* Suggest a new automation idea
* Improve documentation or structure
* Share your own Python-for-DevOps script

Feel free to **open an issue or pull request**.

---

## 🏁 License

This repository is licensed under the **MIT License** — free to use, modify, and share.


