# Deploy the identity resources
After configuring a valid bootstrap AWS profile:

```bash
export AWS_PROFILE = "dev"

aws sts get-caller-identity
pulumi preview
pulumi up
```
