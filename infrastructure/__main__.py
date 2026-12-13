import os
import json

import pulumi
import pulumi_aws as aws


config = pulumi.Config()

account_id = config.require("accountId")
github_owner = config.require("githubOwner")
github_repo = config.require("githubRepo")
artifact_bucket = config.require("artifactBucket")

region = aws.get_region().region



bucket = aws.s3.Bucket(
    "artifacts",
    bucket=artifact_bucket,
    # region=region,
    # account_id=account_id
)

# GitHub's public OIDC issuer.
github_oidc = aws.iam.OpenIdConnectProvider(
    "github-oidc",
    url="https://token.actions.githubusercontent.com",
    client_id_lists=["sts.amazonaws.com"],
)

# Only this repository's main branch may assume the role.
trust_policy = pulumi.Output.all(
    github_oidc.arn
).apply(
    lambda values: json.dumps({
        "Version": "2012-10-17",
        "Statement": [{
            "Effect": "Allow",
            "Principal": {"Federated": values[0]},
            "Action": "sts:AssumeRoleWithWebIdentity",
            "Condition": {
                "StringEquals": {
                    "token.actions.githubusercontent.com:aud":
                        "sts.amazonaws.com",
                    "token.actions.githubusercontent.com:sub":
                        f"repo:{github_owner}/{github_repo}:ref:refs/heads/main",
                }
            },
        }],
    })
)

deployment_role = aws.iam.Role(
    "github-deployment-role",
    name="github-artifact-deployer",
    assume_role_policy=trust_policy,
    description="GitHub Actions role for uploading deployment artifacts",
    tags={
        "ManagedBy": "Pulumi",
        "Purpose": "GitHubActionsDeployment",
    },
)

artifact_policy = aws.iam.RolePolicy(
    "github-artifact-policy",
    role=deployment_role.id,
    policy=pulumi.Output.json_dumps({
        "Version": "2012-10-17",
        "Statement": [{
            "Effect": "Allow",
            "Action": [
                "s3:PutObject",
            ],
            "Resource": f"arn:aws:s3:::{artifact_bucket}/releases/*",
        }],
    }),
)

pulumi.export("bucket.id", bucket.id)
pulumi.export("github_oidc.id", github_oidc.id)
pulumi.export("artifact_policy.id", artifact_policy.id)
pulumi.export("deploymentRoleArn", deployment_role.arn)
pulumi.export("account_id", account_id)
pulumi.export("region", region)

