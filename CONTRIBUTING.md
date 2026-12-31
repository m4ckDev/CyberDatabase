\# Contributing to CyberDatabase



Thank you for contributing to CyberDatabase and CyberDB CLI.



We welcome contributions from security professionals,

developers, researchers, and the open-source community.



\## Development Workflow



1\. Fork the repository.

2\. Create a feature branch.

3\. Implement and document your changes.

4\. Add automated tests.

5\. Run the existing test suite.

6\. Submit a pull request into main.



\## Development Setup



```bash

git clone https://github.com/m4ckDev/CyberDatabase.git

cd CyberDatabase

python -m pip install -e ./cli

```



\## Testing



```bash

python -m unittest discover -s cli/tests -v

```



For Docker-related changes:



```bash

docker compose -f cli/compose.yaml build

docker compose -f cli/compose.yaml run --rm cyberdb version

```



\## Code Standards



\- Write clear, maintainable Python code.

\- Use descriptive names and appropriate error handling.

\- Prefer read-only security operations where practical.

\- Avoid unnecessary dependencies.

\- Maintain Windows, Linux, and macOS compatibility.

\- Include tests for new functionality.

\- Avoid embedding credentials or sensitive information.

\- Document operational limitations.



\## Security Requirements



\- Use authorized environments and synthetic test data.

\- Never commit credentials, private keys, or sensitive logs.

\- Do not introduce undocumented telemetry.

\- Follow least-privilege principles.

\- Report security vulnerabilities privately through SECURITY.md.



\## Pull Request Checklist



\- \[ ] Changes are documented.

\- \[ ] Automated tests pass.

\- \[ ] Relevant security implications are documented.

\- \[ ] No secrets or sensitive information are included.

\- \[ ] Third-party attribution is preserved.

\- \[ ] CI checks pass.



\## Licensing



Contributions to the original CyberDB CLI are submitted under

the Apache License, Version 2.0.



Contributors must have the necessary rights to submit their work.



Third-party projects and imported material retain their respective

licenses. Do not remove attribution or relicense third-party content.



\## Community Standards



Be professional, respectful, constructive, and welcoming.



\## Security Reports



See \[SECURITY.md](SECURITY.md) for vulnerability disclosure.

