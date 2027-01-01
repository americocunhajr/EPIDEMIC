# Security policy

Please report security concerns privately using the repository's Security tab if private vulnerability reporting is enabled, or contact the maintainer via https://americocunha.org/. Do not disclose credentials or sensitive information in public issues.

## Maintenance

- Keep HTTPS enforcement and custom-domain verification enabled where applicable.
- Review dependency and GitHub Actions updates; keep third-party scripts version-pinned with verified integrity.
- Review website changes before publishing, retain the last known-good commit, and verify the live website, images, and interactive controls after deployment.
- If an incident is suspected, revoke exposed credentials, inspect repository activity, restore a verified known-good revision, and verify the deployment and DNS before resuming updates.

The HTML Content Security Policy is intentionally scoped to scripts, base URLs, embedded objects, and form destinations. Hosting-edge response headers and account settings require separate configuration.
