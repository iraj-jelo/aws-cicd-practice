<img width="2412" height="1059" alt="image" src="https://github.com/user-attachments/assets/21d10bf0-4cdc-47ad-ba5d-8a8747703d5f" />


# AWS CI/CD Practice

A small AWS identity and artifact setup for practicing CI/CD with Pulumi and GitHub Actions.

The Pulumi program creates an S3 artifact bucket, a GitHub OIDC identity provider, and an IAM role that GitHub Actions can assume for artifact uploads. The IAM trust policy is restricted to this repository's `main` branch.

## Architecture

```text
GitHub Actions (main branch)
        |
        | OIDC identity token
        v
AWS IAM OIDC provider
        |
        v
github-artifact-deployer
        |
        | s3:PutObject on releases/*
        v
S3 artifact bucket
```

The deployed resources are:

| Resource | Purpose |
| --- | --- |
| S3 bucket | Stores release artifacts |
| GitHub OIDC provider | Establishes trust with `token.actions.githubusercontent.com` |
| IAM deployment role | Allows GitHub Actions to upload artifacts |
| IAM role policy | Limits writes to `releases/*` in the configured bucket |

## Prerequisites

- Python 3
- [Pulumi CLI](https://www.pulumi.com/docs/iac/get-started/install/)
- AWS CLI
- AWS credentials or access to an AWS emulator

Install the Pulumi Python dependencies:

```bash
cd infrastructure
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configure Pulumi

Create the development stack configuration from the sample if needed:

```bash
cp Pulumi.development.yaml.sample Pulumi.development.yaml
```

The sample configuration is designed for a local AWS emulator. Review it and replace emulator values before using a real AWS account.

Set the required project values with Pulumi:

```bash
pulumi stack init development
pulumi config set accountId <aws-account-id>
pulumi config set githubOwner <github-owner>
pulumi config set githubRepo <github-repository>
pulumi config set artifactBucket <globally-unique-bucket-name>
```

For a real AWS deployment, authenticate the AWS CLI with a profile that has permission to manage S3 and IAM resources, then export that profile:

```bash
export AWS_PROFILE=<profile-name>
aws sts get-caller-identity
```

## Deploy

Preview and deploy the infrastructure:

```bash
cd infrastructure
pulumi preview
pulumi up
```

After deployment, Pulumi exports the deployment role ARN:

```bash
pulumi stack output deploymentRoleArn
```

Use that ARN in a GitHub Actions workflow that requests OIDC credentials and uploads artifacts to `releases/`:

```yaml
permissions:
  id-token: write
  contents: read

steps:
  - uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: <deployment-role-arn>
      aws-region: us-east-1

  - run: aws s3 cp my-release.zip s3://<artifact-bucket>/releases/my-release.zip
```

The trust policy currently accepts only:

```text
repo:<github-owner>/<github-repository>:ref:refs/heads/main
```

## Local emulator workflow

The repository includes setup and configuration samples for a local AWS emulator. Copy the environment template and provide the emulator credentials:

```bash
cd infrastructure
cp .env.sample .env
cp Pulumi.development.yaml.sample Pulumi.development.yaml
./setup.sh
```

Keep `.env` and `Pulumi.development.yaml` private. Both are ignored by Git.

## Teardown

Destroy the resources created by the current stack:

```bash
cd infrastructure
pulumi destroy
```

## Project structure

```text
.
├── infrastructure/
│   ├── __main__.py                        # Pulumi resource definitions
│   ├── Pulumi.yaml                        # Pulumi project metadata
│   ├── Pulumi.development.yaml.sample     # Development/emulator stack sample
│   ├── requirements.txt                   # Pulumi Python dependencies
│   ├── setup.sh                           # Emulator-oriented deployment script
│   ├── cleanup.sh                         # Stack destruction helper
│   └── test.sh                            # Test script placeholder
└── README.md
```
