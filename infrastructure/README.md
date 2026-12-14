# Infrastructure

This directory contains a Python Pulumi program that creates:

- An S3 artifact bucket.
- An AWS IAM OIDC provider for GitHub Actions.
- A deployment IAM role restricted to the configured GitHub repository and `main` branch.
- A role policy permitting `PutObject` under `releases/*`.

See the [project README](../README.md) for setup, deployment, and GitHub Actions usage.

## Required configuration

The program expects these Pulumi configuration values:

| Key | Description |
| --- | --- |
| `accountId` | AWS account identifier |
| `githubOwner` | GitHub repository owner |
| `githubRepo` | GitHub repository name |
| `artifactBucket` | S3 artifact bucket name |

Set them with:

```bash
pulumi config set accountId <aws-account-id>
pulumi config set githubOwner <github-owner>
pulumi config set githubRepo <github-repository>
pulumi config set artifactBucket <globally-unique-bucket-name>
```

## Commands

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

pulumi preview
pulumi up
pulumi stack output deploymentRoleArn
pulumi destroy
```
