# Push Standard Banner

This repo demonstrate how to setup a GitLab CI/CD pipeline to deploy a standard banners.

When a change to `standard-banner.yaml` is committed and pushed to the default branch, the pipeline runs `update_device.py` to deploy the banner to the IOS XR devices. The GitLab runner must be configured and able to reach the devices over SSH.
