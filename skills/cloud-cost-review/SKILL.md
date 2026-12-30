---
name: cloud-cost-review
description: Reviews cloud spending on AWS, Azure or Google Cloud and ranks savings by value and risk. Use when asked to analyze a cloud bill, reduce cost, rightsize resources or plan reservations and commitments.
---

# Cloud cost review

Find savings that survive contact with production.

## Before you start

Use a cost export and utilization data covering at least one full business cycle. State the period, currency and whether figures include discounts, credits and tax.

## Check, in this order

1. **Waste.** Unattached disks, old snapshots, idle load balancers and addresses, forgotten test environments.
2. **Schedule.** Non-production systems that run at night and on weekends.
3. **Size.** Compare CPU, memory, disk and network. Low CPU alone does not prove a machine is too large.
4. **Storage and logs.** Tiering, retention, and logs nobody reads. Include retrieval and early deletion charges.
5. **Data transfer.** Traffic between zones and regions, NAT processing and internet egress.
6. **Commitments last.** Reserve only what remains after the steps above, or you lock in the waste.

Keep capacity that exists for failover or peak load. It looks idle by design.

## Report

Give a table of action, monthly saving, effort, risk and owner, sorted by saving. Show the arithmetic and the price source. Do not count the same resource twice when two actions affect it. Check current prices, and label anything you could not check as an estimate.
