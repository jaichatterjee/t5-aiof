# Security Policy

## Reporting a vulnerability
Do not publish exploitable vulnerabilities, credentials, tokens or sensitive personal data in public issues.

Use GitHub's private vulnerability reporting feature if enabled. Otherwise contact the repository maintainer through a private channel listed on the maintainer's GitHub profile.

Include affected component/version, impact, reproduction steps and suggested mitigation. Allow reasonable time for investigation and remediation before public disclosure.

## Scope
Reports may include prompt-injection weaknesses, unsafe tool authorization patterns, insecure examples, accidental secret exposure or vulnerabilities in repository automation.

## Security principles
- Never commit secrets or real user data.
- Treat external content and tool outputs as untrusted.
- Use least privilege in CI and integrations.
- Review third-party actions before use.
- Do not interpret this framework as a security certification.
