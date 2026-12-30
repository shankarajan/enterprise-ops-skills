---
name: compliance-evidence-review
description: Reviews whether evidence supports NIST SP 800-53, ISO 27001, SOC 2, HIPAA, PCI DSS or FedRAMP requirements, and finds gaps and reuse. Use when asked to prepare for an audit, map controls between frameworks, or judge compliance evidence.
---

# Compliance evidence review

Auditors test what happened, not what was planned. Judge each item by what it proves.

## Before you start

Ask which frameworks, which systems and which period are in scope, and who the auditor is. Ask that patient data, card numbers and secrets are removed. Work from reference numbers. Do not reproduce the text of ISO, SOC 2 or PCI DSS documents.

## Check

1. **Scope.** Systems, locations, suppliers and dates are written down. Most audit surprises begin here.
2. **Real activity.** A policy or a setting is not proof that something was done. Look for a date, a person, a decision and a result.
3. **Period.** The evidence covers the whole audit period, not one good day.
4. **Reuse.** Map one activity to every framework in scope, and name the reference for each. Say **supports**, not satisfies.
5. **Strictest rule.** If frameworks differ, use the strictest frequency or method. PCI DSS often states one, and ISO 27001 depends on the risk assessment.
6. **Shared responsibility.** For cloud services, separate what the provider covers from what remains with the customer. A provider certificate does not cover the customer’s settings.
7. **Follow-up.** Findings from scans, reviews and tests lead to a ticket that was closed.
8. **Current rules.** Look up the present version and dates of each framework. FedRAMP and HIPAA are both changing. Do not rely on memory.

## Adjust to the situation

- **HIPAA:** begin with the risk analysis, and check agreements with business associates.
- **PCI DSS:** begin with where card data flows, because reducing scope removes work.
- **SOC 2:** ask if the report covers one date or a period. A period needs samples.
- **ISO 27001:** check the Statement of Applicability, internal audit and management review as well as technical controls.
- **FedRAMP:** confirm the path, Rev5 or 20x, before you map anything.

## Report

Start with what would most likely fail today. Then give a table with control, evidence, frameworks supported, age, gap and owner. Mark every mapping as your reading, for the auditor to confirm. End with a collection list that covers the most requirements with the fewest activities. Never state that an organization is compliant or certified.
