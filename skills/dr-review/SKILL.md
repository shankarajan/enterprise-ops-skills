---
name: dr-review
description: Reviews disaster recovery plans, runbooks and test results against RTO and RPO targets. Use when asked to assess recovery readiness, write a failover runbook or plan a disaster recovery test.
---

# Disaster recovery review

Judge recovery by what has been tested, not by what the design should achieve.

## Before you start

Collect the recovery time objective (RTO), recovery point objective (RPO), dependencies and latest test result for each service. Mark anything missing as unknown.

## Check

1. **Targets.** Set by the business, and no tighter than what each dependency can meet.
2. **Evidence.** Date, scope and measured result of the last test. A successful backup job is not a restore test.
3. **Order.** Identity, DNS, networking and secrets come back before the services that need them. Look for circular dependencies.
4. **Independence.** Whether recovery relies on something in the failed location, including the runbook, the password vault and the sign-in system.
5. **Clean recovery.** For ransomware, at least one copy that production administrators cannot delete, and a way to confirm a recovery point is clean. Replication copies damage too.
6. **Split operation.** How the original site is kept from accepting writes after failover.
7. **Capacity.** Quotas, licenses and hardware in the recovery location cover the full load.
8. **Return.** Failback is written down and has been tested.

## Report

Give a table of service, target, tested result, test date and gap. Then list the gaps in the order to fix them. Never report a target as met without a test result. If asked for a runbook, give each step an owner, an expected result and a check.
