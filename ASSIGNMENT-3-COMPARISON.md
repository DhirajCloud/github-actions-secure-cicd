# Assignment 3: GitHub Actions vs GitLab CI

## 1. Introduction

GitHub Actions and GitLab CI/CD are modern automation platforms used to implement continuous integration and continuous deployment.

Both platforms support automated builds, testing, deployment, secrets management, and reusable pipeline configurations.

## 2. Technical Comparison Matrix

| Feature | GitHub Actions | GitLab CI |
|---|---|---|
| Pipeline Configuration | YAML workflow files | `.gitlab-ci.yml` |
| Configuration Location | `.github/workflows/` | Repository root |
| Runner Model | GitHub-hosted and self-hosted runners | GitLab-hosted and self-managed runners |
| Execution Environment | Ubuntu, Windows, macOS and self-hosted | Linux, Windows, macOS and self-managed |
| Job Execution | Jobs contain steps and run on runners | Jobs contain scripts and run on runners |
| Parallel Execution | Matrix builds and parallel jobs | `parallel` keyword and parallel matrix |
| Dependency Caching | `actions/cache` and setup-action caching | `cache` keyword with cache keys |
| Artifact Storage | Upload and download artifact actions | `artifacts` keyword |
| Secrets Management | GitHub Encrypted Secrets | CI/CD Variables |
| Secret Protection | Secret masking and environment protection | Masked and protected variables |
| Pipeline Reusability | Reusable workflows and composite actions | Includes, components and child pipelines |
| Syntax Flexibility | Expressions, contexts, conditions and actions | YAML, rules, variables and scripts |
| Container Support | Docker containers and container actions | Docker executor and Kubernetes executor |
| Integration | Strong GitHub ecosystem integration | Strong GitLab DevOps ecosystem integration |

## 3. Runner Execution Models

### GitHub Actions

- Supports GitHub-hosted runners.
- Supports self-hosted runners.
- Each job executes on a runner.
- Supports Ubuntu, Windows and macOS environments.
- Matrix strategy enables parallel testing across multiple versions.

### GitLab CI

- Supports GitLab-hosted runners.
- Supports self-managed runners.
- Supports Shell, Docker, Kubernetes and other executors.
- Jobs are scheduled through GitLab Runner.
- Supports parallel jobs and parallel matrix execution.

## 4. Caching Mechanisms

### GitHub Actions

- Uses `actions/cache` to store dependencies.
- Supports cache keys and restore keys.
- Setup actions for Python and Node.js support dependency caching.
- Caches can be shared across workflow runs when access rules permit.

### GitLab CI

- Uses the `cache` keyword in `.gitlab-ci.yml`.
- Supports cache keys and fallback keys.
- Supports cache policies such as `pull`, `push` and `pull-push`.
- Runner configuration determines where caches are stored.

## 5. Syntax Flexibility

### GitHub Actions

- Uses YAML workflow definitions.
- Supports expressions and conditional execution.
- Supports reusable workflows and custom actions.
- Provides matrix strategies for multiple runtime combinations.
- Integrates directly with GitHub repositories and events.

### GitLab CI

- Uses YAML pipeline definitions.
- Supports stages, jobs, rules and workflow conditions.
- Supports include templates and reusable components.
- Supports child pipelines and dynamic pipeline generation.
- Provides flexible runner and executor configuration.

## 6. Security and Secret Management

### GitHub Actions

- Stores credentials using GitHub Encrypted Secrets.
- Injects secrets through environment variables.
- Supports environment protection rules and reviewers.
- Masks registered secrets in workflow logs.

### GitLab CI

- Stores credentials using CI/CD Variables.
- Supports masked and protected variables.
- Supports environment-scoped variables.
- Can integrate with external secret-management systems.

In both platforms, credentials should never be hardcoded or committed to source control.

## 7. Conclusion

GitHub Actions is particularly suitable for projects hosted on GitHub because of its native repository integration, reusable actions and matrix execution capabilities.

GitLab CI provides a comprehensive DevOps platform with flexible runner executors, pipeline stages, caching and integrated repository management.

Both platforms provide enterprise-grade CI/CD capabilities. The selection depends on repository hosting, infrastructure, security requirements and organizational workflows.
