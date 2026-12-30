---
name: vmware-nsx-review
description: Reviews VMware vSphere, VMware Cloud Foundation (VCF) and NSX for unsupported versions, upgrade blockers, exposed management, and open distributed firewall rules. Use when asked to review vCenter, ESX, an upgrade or conversion to VCF 9, NSX segmentation or VMware security advisories.
---

# VMware, VCF and NSX review

Control of vCenter is control of everything it runs. Review the platform first, then the workloads.

## Before you start

Ask for exact builds of vCenter, ESX, NSX and SDDC Manager, the target release if there is one, and exports of roles and firewall rules with names and addresses removed. Work from exports. Do not connect or change anything.

## Check

1. **Versions.** Compare every build with the newest VMware security advisories and the support dates. Look both up. Do not rely on memory. NSX and SDDC Manager have their own advisories.
2. **Upgrade path.** Check the exact source and target builds in the vendor matrix. A newer patch can block a move to a release that was built earlier.
3. **VCF 9 blockers.** Enhanced Linked Mode, Lifecycle Manager baselines, standard switches, older NSX versions, and add-ons that do not support the target.
4. **Management access.** Management interfaces are on their own network. Administrators have named accounts and a second factor. Emergency accounts are sealed and tested.
5. **Hosts.** Shell and SSH are off when not in use, time is synchronized, and logs are sent elsewhere.
6. **Firewall default.** NSX allows all traffic until the default rule is changed. State clearly whether it still does.
7. **Exclusion list.** Management appliances belong there. Everything else on it is unprotected and needs a reason.
8. **Rules.** Find any-to-any rules, rules with no hits, rules without logging, and fixed addresses where a group would do. Check that shared services are allowed before the default is changed.
9. **Underlay.** MTU is large enough from end to end for the overlay, and edge nodes are redundant.
10. **Recovery.** vCenter, SDDC Manager and NSX have backups outside the platform, with passwords stored separately, and a restore was tested.

## Adjust to the situation

- **Conversion to VCF:** give an ordered list of blockers, with the ones that need downtime marked.
- **Segmentation:** go one application at a time, using at least a month of observed traffic, and keep a tested way back.
- **After an advisory:** begin with what is exposed and which virtual machines meet the conditions, then the patch order.
- **Leaving VMware:** list each control that NSX and vSphere provide today, and its replacement.

## Report

Start with a verdict: **Patch now**, **Blocked for this upgrade**, **Improve** or **In good order**. List findings by risk with the evidence, the fix and whether it needs downtime. Then give the order of work, with a way back for each step. Name the advisories and matrix you used, with their dates, and list what the exports did not show.
