# For this scipt we will need the sdk for python AWS.
import boto3

# Creating client for s3 ("a virtual human.")
s3 = boto3.client('s3')

# Now we ask S3 for the bucket list. This is going to return a dictionary.
# The important object for us inside that dictionary is the 'Buckets' list.
s3_answer = s3.list_buckets()

# At this stage we have the list with the buckets so we need to iterate through each bucket.
# Inside the buckets list, each bucket is represented as a dictionary.
# For now we need the 'Name' key for each one.
for bucket in s3_answer['Buckets']:
	bucket_name = bucket['Name']

	# For each bucket, we get a dictionary containing the versioning status.
	versioning = s3.get_bucket_versioning(Bucket=bucket_name)

	# Now we just print the name and status of each bucket.
	print(bucket_name, ":", versioning.get('Status', 'Off'))

# Next step for v2 of this script is rewrite as a bash script and add try, except statements.
