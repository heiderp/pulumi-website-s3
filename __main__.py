import pulumi
import json
from pulumi_aws import s3
import os
import mimetypes
from dotenv import load_dotenv

load_dotenv()

content_dir = os.getenv("PATH_CONTENT_WEBSITE")

if content_dir is None:
    current_workdir = os.getcwd()
    content_dir = f"{ current_workdir }/website"

if not os.path.exists(content_dir):
    raise Exception(f"The folder ${content_dir} not exists.")

print(content_dir)
bucket = s3.Bucket("website-test")

bucket_public_access = s3.BucketPublicAccessBlock(
    "website-test_public_access_block",
    bucket=bucket.id,
    block_public_acls=False,
    block_public_policy=False,
    ignore_public_acls=False,
    restrict_public_buckets=False,
)

website_config = s3.BucketWebsiteConfiguration(
    "website_test_config",
    bucket=bucket.id,
    index_document=s3.BucketWebsiteConfigurationIndexDocumentArgs(suffix="index.html"),
    error_document=s3.BucketWebsiteConfigurationErrorDocumentArgs(key="error.html"),
)


for file in os.listdir(content_dir):
    filepath = os.path.join(content_dir, file)
    mime_type, _ = mimetypes.guess_type(filepath)
    s3.BucketObject(
        file,
        bucket=bucket.id,
        source=pulumi.FileAsset(filepath),
        content_type=mime_type,
    )

policy_json = bucket.id.apply(
    lambda b: json.dumps(
        {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": "*",
                    "Action": ["s3:GetObject"],
                    "Resource": [f"arn:aws:s3:::{b}/*"],
                }
            ],
        }
    )
)

bucket_policy = s3.BucketPolicy(
    "bucket_website_policy", bucket=bucket.id, policy=policy_json
)

pulumi.export("bucket_name", bucket.id)
pulumi.export("website_url", bucket.bucket_domain_name.apply(lambda d: f"http://{d}"))
