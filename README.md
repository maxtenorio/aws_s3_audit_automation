# AWS S3 Simple Bucket Versioning Audit Automation Script

This is a simple script for Versioning audit in your S3 Buckets.

## Learning objectives
1. Start using boto3 library for calling AWS services.
2. Automate an auditing process instead of click buttons in the console.

## === Use (Bash Shell) ===
1. Clone the repo.
2. Create a python virtual environment: `python -m venv venv`.
3. Activate the venv and install requeriments: `pip install -r requirements.txt`.
4. Execute: `python scripts/s3_audit.py`.

## AWS Cost breakdown
**AWS S3 API** ListBuckets and Getversioning ---> $0.00 (Free Tier capped to 2k get requests a month.)
**AWS S3 Buckets** Bucket creation ---> $0.00 (Bucket creation are free unless I start uploading files.)  

