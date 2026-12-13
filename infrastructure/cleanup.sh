#!/bin/bash

set -a
source .env
set +a

pulumi destroy --yes
