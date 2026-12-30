---
name: iam-review
description: Reviews cloud IAM policies and role assignments for excess access on AWS, Azure or Google Cloud. Use when asked to review, tighten or approve an IAM policy, role, trust policy or access request.
---

# IAM review

Find access that is broader than the job needs, and propose the smallest safe replacement.

## Before you start

- Work from the policy text or exported assignments. Do not change live access.
- Establish who or what uses the identity, and what it must do. If that is not stated, list it as an open question. Do not guess.

## Check

1. **Who can assume it.** Public principals, whole-account trust, external accounts without an external ID, and federated trust without subject and audience conditions.
2. **What it can do.** Full wildcards, service wildcards, and `Allow` combined with `NotAction` or `NotResource`.
3. **Where it applies.** All resources, or a subscription, organization or project scope where a smaller one would work.
4. **Privilege escalation.** The ability to grant access or run code as a stronger identity:
   - AWS: `iam:PassRole`, `iam:CreatePolicyVersion`, `iam:AttachRolePolicy`, `iam:PutRolePolicy`, `iam:UpdateAssumeRolePolicy`
   - Azure: Owner, User Access Administrator, Role Based Access Control Administrator, `Microsoft.Authorization/roleAssignments/write`
   - Google Cloud: `iam.serviceAccounts.actAs`, `iam.serviceAccounts.getAccessToken`, `iam.serviceAccountKeys.create`, `setIamPolicy` permissions
5. **How long it lasts.** Long-lived keys, standing administrator access and unused identities.

Judge the combination, not each line alone. Permission to pass a role plus permission to create compute can equal the rights of the strongest passable role.

## Report

Order findings by impact. For each one give the statement, what an attacker or a mistake could do with it, and the replacement policy. Mark a replacement as untested. End with open questions and what you did not see, such as organization policies, permission boundaries and group membership.
