#!/bin/bash
set -eux

set -a
source .env
set +a

# aws-emulator variables
export AWS_ENDPOINT_URL=https://127.0.0.1:9297
export AWS_SHARED_CREDENTIALS_FILE=~/.aws/emulator/9297/emulator_credentials
export AWS_CONFIG_FILE=~/.aws/emulator/9297/config
export AWS_CA_BUNDLE=~/.aws/emulator/9297/ca.pem
export AWS_EC2_METADATA_DISABLED=true
export AWS_DISABLE_HOST_PREFIX_INJECTION=true
export AWS_REGION=us-east-1
export AWS_DEFAULT_REGION=us-east-1

export ACCOUNT_ID=000000000000 # the account id of aws-emulator
export GITHUB_OWNER=iraj-jelo
export GITHUB_REPOSITORY=aws-cicd-practice
export ARTIFACT_BUCKET=artifacts

# create a profile

aws configure set region us-east-1 --profile dev
aws configure set endpoint_url http://127.0.0.1:9297 --profile dev
aws configure set output json --profile dev
# aws configure set source_profile default --profile dev


# login to the profile if `source_profile` wasn't set

aws configure set aws_access_key_id $AWS_ACCESS_KEY_ID --profile dev
aws configure set aws_secret_access_key $AWS_SECRET_ACCESS_KEY --profile dev
# or use:
# aws login --profile dev

# Ensure the artifact bucket exists before Pulumi reconciles it.
# if ! aws s3api head-bucket --bucket "$ARTIFACT_BUCKET" >/dev/null 2>&1; then
#     aws s3api create-bucket --bucket "$ARTIFACT_BUCKET"
# fi


# config Pulumi

pulumi config set accountId $ACCOUNT_ID
pulumi config set githubOwner $GITHUB_OWNER
pulumi config set githubRepo $GITHUB_REPOSITORY
pulumi config set artifactBucket $ARTIFACT_BUCKET

export AWS_PROFILE=dev

aws sts get-caller-identity

# pulumi preview
# The refresh should remove the missing bucket from state,
# after which pulumi up creates it normally.
pulumi refresh --yes
pulumi up --yes
