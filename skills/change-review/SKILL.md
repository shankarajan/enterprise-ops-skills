---
name: change-review
description: Reviews an infrastructure change before it runs, including Terraform or Bicep plans, change tickets and maintenance steps. Use when asked to check a plan, change request, upgrade or cutover for risk and rollback.
---

# Change review

Decide whether a change is ready to run, and say exactly what is missing if it is not.

## Before you start

- Read the plan output or the actual steps. A description of a change is not evidence of what it does.
- Do not run the change.

## Check

1. **Destruction.** Every delete and replace. In a Terraform plan, `-/+` and "forces replacement" both destroy the existing resource. Name anything that holds data.
2. **Reach.** What depends on the changed item: DNS, certificates, identity, routes, firewalls and shared services.
3. **Lockout.** Whether the change could cut off the access needed to undo it.
4. **Order.** Whether dependencies change first, and what users see between steps.
5. **Rollback.** Real steps, the time they need, and the point after which they no longer work. "Restore from backup" counts only if a restore was tested.
6. **Proof.** A check for each step that shows it worked, and a stop condition that says when to roll back.

## Report

Start with one verdict: **Ready**, **Ready after fixes** or **Not ready**. Then list blockers, followed by lesser risks. Quote the plan line or step behind each finding. End with a short go or no-go checklist for the person running it.
