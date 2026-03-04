# AWS S3 Simple Bucket Versioning Audit Automation Script

This is a simple script for Versioning audit in your S3 Buckets.

## === Problem ===
Mistakes happen and we cannot wait until important files dissapear to start having a protection mechanism.
AWS S3 versioning is a key feature of buckets to have multiple copies of your files every time a change is made.
This script can help to audit your AWS S3 buckets so you can easily list the versioning status of each one.

## === Learning objectives ===
1. Start using boto3 library for calling AWS services.
2. Automate an auditing process instead of click buttons in the console.

## === Use (Bash Shell) ===
1. Clone the repo.
2. Create a python virtual environment: `python -m venv venv`.
3. Activate the venv and install requeriments: `pip install -r requirements.txt`.
4. Execute: `python scripts/s3_audit.py`.

## === AWS Cost breakdown ===
**AWS S3 API** ListBuckets and Getversioning ---> $0.00 (Free Tier capped to 2k get requests a month.)
**AWS S3 Buckets** Bucket creation ---> $0.00 (Bucket creation are free unless I start uploading files.)  

