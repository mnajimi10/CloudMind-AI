
# Azure Resource Tagging Best Practices

## 1. Introduction

Resource tagging is a governance practice that
associates metadata with cloud resources.

Tags help organizations understand resource ownership,
business purpose and cost allocation.

## 2. Recommended Tags

A standard tagging strategy can include:

- environment: production, development or testing.
- owner: team or person responsible for the resource.
- project: business project associated with the resource.
- cost_center: financial cost center.
- application: application using the resource.

## 3. Cost Allocation

Tags can be used to group cloud costs by environment,
project, team or application.

This improves financial transparency and helps
FinOps teams identify spending patterns.

## 4. Governance Rules

Recommended practices:

- Define mandatory tags.
- Apply consistent tag names and values.
- Validate tags during resource deployment.
- Review resources with missing tags.
- Automate tagging policies where possible.

## 5. Important Limitation

Tags are metadata and do not automatically
reduce cloud costs.

Their primary purpose is to improve governance,
visibility and cost allocation.
