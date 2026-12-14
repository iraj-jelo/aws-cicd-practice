<img width="2412" height="1025" alt="image" src="https://github.com/user-attachments/assets/3b823222-4671-46aa-ab74-81af607e5cc6" />


# AWS CI/CD for developing/testing purposes 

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

