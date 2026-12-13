# Executing self-hosted runner

```sh
# Create a folder
mkdir actions-runner && cd actions-runner
# Download the latest runner package
curl -O -L https://github.com/actions/runner/releases/download/v2.338.2/actions-runner-linux-x64-2.338.2.tar.gz
# Extract the installer
tar xzf ./actions-runner-linux-x64-2.338.2.tar.gz

# Configure the runner (replace URL and token)
.\config.cmd --url https://github.com/OWNER/REPO --token YOUR_TOKEN

# Start the runner
.\run.cmd
```

Example workflow:

```sh
jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build
        run: msbuild MyApp.sln
```