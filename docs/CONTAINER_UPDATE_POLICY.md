\# CyberDB Container Security and Update Policy



\## Purpose



Establish a controlled and auditable process for maintaining

CyberDB container images and their software dependencies.



\## Approved Base Image



CyberDB uses the official Python Alpine container image.



The base image must be referenced using an explicit SHA-256

registry digest in cli/Dockerfile.



Base image changes require review and validation before release.



\## Update Frequency



\- Review upstream container updates weekly.

\- Review security advisories as they become available.

\- Prioritize critical and high-severity security updates.



These are project maintenance targets, not guaranteed SLAs.



\## Approved Update Procedure



1\. Create a dedicated development branch.

2\. Pull the proposed base image from its approved source.

3\. Verify and record the proposed registry digest.

4\. Review upstream changes and available security updates.

5\. Update the pinned Dockerfile reference.

6\. Build a new candidate image.

7\. Run the complete automated test suite.

8\. Verify hardened container execution.

9\. Generate an SPDX software bill of materials.

10\. Conduct a container vulnerability assessment.

11\. Review vulnerability findings.

12\. Record the final image identifier and source commit.

13\. Submit a pull request with the assessment results.

14\. Merge only after required checks pass.

15\. Publish approved release artifacts.



\## Vulnerability Policy



| Severity | Requirement |

|---|---|

| Critical | Release blocked |

| High | Release blocked |

| Medium | Document and prioritize remediation |

| Low | Track and monitor |

| Unknown | Investigate and classify |

| Scanner failure | Release blocked pending assessment |



The current automated release gate rejects any reported critical

or high-severity vulnerability.



Exceptions require an explicitly documented and reviewed change

to the security policy. Findings must not be silently suppressed.



\## Required Assessment Artifacts



Each approved build should retain:



\- Source commit identifier

\- Base image registry digest

\- Final container image identifier

\- Scanner image digest

\- Vulnerability assessment report

\- SPDX SBOM

\- Artifact checksums

\- Automated test results



Where practical, also retain the vulnerability database version

and assessment timestamp.



\## Deployment Requirements



Enterprise deployments should:



\- Run the container as a non-root user.

\- Use a read-only container filesystem.

\- Restrict network access.

\- Drop unnecessary Linux capabilities.

\- Prevent privilege escalation.

\- Protect mounted repositories, logs, and report directories.

\- Review updates before production deployment.



\## Rollback



Retain previously approved deployment artifacts and their digests.



If an update introduces operational issues, restore a previously

approved image after reviewing its current security posture.



Do not assume an older approved image remains secure indefinitely.



\## Reproducibility Limitations



The base image and vulnerability scanner are digest-pinned.



However, operating system package updates and Python build

dependencies may resolve differently between builds.



Every rebuilt image must therefore be treated as a new artifact

and independently assessed.



Fully reproducible builds remain a future improvement.



\## Responsible Maintenance



Security findings are reviewed transparently.



A passing vulnerability scan does not guarantee that an image

is free from security weaknesses.



CyberDB is maintained by m4ckDev.

