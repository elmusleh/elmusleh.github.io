#!/bin/bash
set -e
echo "Running portfolio deployment sequence..."
docker build -t portfolio-site .
docker run --rm portfolio-site lighthouserc
# Add your deployment/push command here
echo "Deployment sequence complete."
