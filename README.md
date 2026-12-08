# Assignment 3: Modern CI/CD Platforms & Secure Secret Management

## 1. Project Overview

This project demonstrates modern Continuous Integration and Continuous Deployment (CI/CD) practices using GitHub Actions and GitLab CI.

It includes Python and Node.js applications, automated unit testing, matrix builds across multiple runtime versions, and secure secret validation.

**Course:** Professional Certification in Cloud Engineering & DevOps  
**Module:** 7 – DevOps Lifecycle & CI/CD Engineering  
**Assignment:** 3 – Modern CI/CD Platforms & Secure Secret Management

## 2. Project Objectives

- Implement CI/CD automation using GitHub Actions.
- Create a GitLab CI pipeline configuration.
- Execute automated Python and Node.js unit tests.
- Demonstrate matrix builds across multiple runtime versions.
- Implement secure secret injection and validation.
- Compare GitHub Actions and GitLab CI/CD.
- Follow secure repository practices and avoid committing credentials.

## 3. Repository Structure

```text
github-actions-secure-cicd/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── python-app/
│   ├── app.py
│   └── test_app.py
│
├── node-app/
│   ├── app.js
│   ├── package.json
│   └── test_app.js
│
├── .gitignore
├── .gitlab-ci.yml
├── ASSIGNMENT-3-COMPARISON.md
└── README.md
```

## 4. GitHub Actions Implementation

The GitHub Actions workflow is defined in:

`.github/workflows/deploy.yml`

The workflow supports:
- Push events to the main branch.
- Pull request events.
- Manual execution through workflow dispatch.
- Automated Python and Node.js testing.
- Matrix-based runtime testing.
- Secure environment secret validation.

### Matrix Configuration

Python versions:
- Python 3.10
- Python 3.11
- Python 3.12

Node.js versions:
- Node.js 22
- Node.js 24

This creates six runtime combinations.

Each matrix job executes both Python and Node.js unit tests.

## 5. GitLab CI Implementation

The GitLab pipeline is defined in:

`.gitlab-ci.yml`

It includes three stages:

1. **Test:** Executes Python unit tests.
2. **Test:** Executes Node.js unit tests.
3. **Security:** Validates required environment variables on the default branch.

The pipeline uses parallel matrix configurations for Python and Node.js runtime versions.

To execute this pipeline, the repository must be available on GitLab with an appropriate GitLab Runner.

## 6. Secure Secret Management

The GitHub Actions workflow uses an environment named `production`.

The following environment secrets are referenced:

- `API_KEY`
- `CLOUD_PROD_TOKEN`

The workflow:
- Injects secrets through environment variables.
- Checks whether required secrets are configured.
- Never prints secret values.
- Uses GitHub encrypted environment secrets.

The GitLab CI configuration references the same variable names.

In GitLab, these must be configured under **Settings → CI/CD → Variables**, with masking and protection enabled as appropriate.

No actual credentials should be committed to the repository.

## 7. Automated Testing

### Python Application

The Python application contains:
- A personalized greeting function.
- An addition function.

Unit tests validate normal and zero-value addition scenarios.

**Local test result:** 3 tests passed.

### Node.js Application

The Node.js application contains:
- A personalized greeting function.
- An addition function.

Unit tests validate both functions and addition with zero.

**Local test result:** 3 tests passed.

## 8. GitHub Actions Execution Results

The GitHub Actions workflow completed successfully.

Verified results:

- Six out of six matrix jobs completed successfully.
- Python unit tests passed across all matrix combinations.
- Node.js unit tests passed across all matrix combinations.
- Secure Secrets Validation completed successfully.
- Overall workflow result: Success.
- Total successful jobs: 7 out of 7.

Note: GitHub Actions displayed non-fatal Node.js 20 deprecation warnings for the action versions used in the workflow. These did not affect the successful execution.

## 9. GitHub Actions vs GitLab CI

A detailed technical comparison is available in:

`ASSIGNMENT-3-COMPARISON.md`

The comparison covers:
- Pipeline configuration and syntax.
- Runner execution models.
- Parallel execution and matrix builds.
- Dependency caching.
- Artifact management.
- Pipeline reusability.
- Security and secret management.

## 10. Security Practices

- Sensitive values are not hardcoded in application source code.
- Environment secrets are used for credential injection.
- Secret values are not printed in CI/CD logs.
- `.gitignore` excludes environment files and private key files.
- Repository permissions are restricted to the minimum required by the workflow.

## 11. Conclusion

This assignment demonstrates how modern CI/CD platforms automate software validation and improve delivery reliability.

GitHub Actions was implemented and successfully executed with Python and Node.js matrix testing and secure secret validation.

A corresponding GitLab CI configuration was also created to demonstrate an alternative CI/CD implementation.

The project highlights automated testing, matrix execution, secure credential handling, and the technical differences between GitHub Actions and GitLab CI/CD.

## 12. Project Repository

GitHub Repository:

https://github.com/DhirajCloud/github-actions-secure-cicd
