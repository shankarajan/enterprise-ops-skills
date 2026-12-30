# VMware, VCF and NSX use cases

Eight situations in vSphere, VMware Cloud Foundation (VCF) and NSX, and how to use these skills for each one. All details are fictional.

Versions, dates and builds were checked against public sources on December 30, 2026. The steps have not been run in a live environment. **Look up the current values before you act.**

| Situation | Skills |
|---|---|
| [1. Plan the end of vSphere 8](#1-plan-the-end-of-vsphere-8) | virtualization-migration, change-review |
| [2. Convert vSphere to VCF 9](#2-convert-vsphere-to-vcf-9) | vmware-nsx-review, change-review |
| [3. Patch ESX and vCenter after an advisory](#3-patch-esx-and-vcenter-after-an-advisory) | vmware-nsx-review, change-review |
| [4. Lock down management access](#4-lock-down-management-access) | vmware-nsx-review, iam-review |
| [5. Divide the network with NSX](#5-divide-the-network-with-nsx) | vmware-nsx-review, change-review |
| [6. Fix a network problem after an NSX change](#6-fix-a-network-problem-after-an-nsx-change) | incident-triage |
| [7. Prove recovery of the platform itself](#7-prove-recovery-of-the-platform-itself) | dr-review |
| [8. Leave VMware without losing security](#8-leave-vmware-without-losing-security) | virtualization-migration, vmware-nsx-review |

## 1. Plan the end of vSphere 8

General support for vSphere 8, NSX 4.x and VCF 5.2.x ends on October 11, 2027. vSphere 7 support already ended on October 2, 2025.

**Ask:** "Compare our options before vSphere 8 support ends: upgrade to version 9, or move away. What decides it?"

**Provide:** Host models and age, versions, licence terms and end date, applications and their owners.

**A good review covers:**

- Hardware is checked against the compatibility guide for the exact target release
- Staying, upgrading and leaving are compared on cost, risk and time, including skills
- Products around vSphere, such as backup, monitoring and storage plug-ins, support the target

**Finished when:** A dated plan exists for every cluster, with an owner, before the budget closes.

## 2. Convert vSphere to VCF 9

An existing vSphere 8 environment will become a VCF 9 instance.

**Ask:** "Find what would block converting this vCenter to VCF 9, and put the fixes in order."

**Provide:** Exact builds of vCenter, ESX and NSX, cluster settings, switch types and the target VCF release.

**A good review covers:**

- Enhanced Linked Mode is removed. It is no longer supported in VCF 9, and must be deactivated before import or conversion
- Clusters use vSphere Lifecycle Manager images. Baselines are not supported
- Networking uses distributed switches, not standard ones
- For NSX, conversion needs VCF 9.0.1 or later, with NSX 4.2.1, vCenter 8.0 Update 3 and ESX 8.0 Update 1 as minimums. Check the values for your exact target
- Some newer vSphere 8 builds cannot move to an older VCF 9 release, because the target was built earlier. Check the upgrade matrix

**Finished when:** The vendor pre-check passes in a copy or a small cluster, and every blocker has a closed ticket.

## 3. Patch ESX and vCenter after an advisory

VMSA-2026-0012, published on December 17, 2026, fixes a critical flaw that can let an administrator inside a virtual machine run code on the host.

**Ask:** "Compare these builds with the newest VMware advisories, and give me a patch order."

**Provide:** Build numbers for every host and vCenter, and which virtual machines use 3D graphics.

**A good review covers:**

- Fixed ESX builds are ESXi80U3m-25926933, 9.0.2.0200-25953133 and 9.1.2.0-25946735
- Fixed vCenter versions are 8.0 U3n, 9.0.2.0400 and 9.1.2.0100
- Later advisories may replace these numbers, so the review looks them up
- NSX, SDDC Manager and VCF Operations have their own advisories
- vCenter has a tested file-based backup before it is updated, and clusters can lose one host

**Finished when:** Every host and vCenter reports a fixed build, and exceptions have an end date.

## 4. Lock down management access

Anyone who controls vCenter controls every virtual machine.

**Ask:** "Review who can administer this environment, and from where."

**Provide:** Role export, identity source, network diagram of management interfaces and host settings.

**A good review covers:**

- Management interfaces are on a separate network, reached through a controlled path
- Administrators sign in with their own account and a second factor. Shared accounts are sealed for emergencies
- Host shell and SSH are off unless in use, and lockdown mode is considered
- Service accounts for backup and monitoring have only the rights they need
- Logs leave the environment

**Finished when:** A normal user network cannot open vCenter, a host or NSX Manager, and an emergency sign-in was tested.

## 5. Divide the network with NSX

All virtual machines can talk to each other. The goal is to allow only what each application needs.

**Ask:** "Review these NSX distributed firewall rules. What is still open, and what might break if we close it?"

**Provide:** Rule export with hit counts, groups and tags, exclusion list and observed traffic for a full month.

**A good review covers:**

- The default rule still allows everything until you change it. Broadcom recommends adding specific allow rules first, and then changing the default to drop or reject
- Shared services such as DNS, time, identity and backup come first
- NSX Manager, vCenter and other management appliances are on the exclusion list, so a mistake cannot lock you out
- Every other entry on the exclusion list has a reason, because it has no firewall protection
- Rules use groups and tags, and logging is on for new rules
- The firewall licence covers the features used

**Finished when:** One application runs with a default drop for a month with no unexplained blocks, and a rollback was tested.

## 6. Fix a network problem after an NSX change

Some virtual machines cannot reach each other since last night.

**Ask:** "Work from these logs and tests to the most likely cause."

**Provide:** Time of the change, one working and one failing pair, trace results, tunnel status and uplink settings.

**A good review covers:**

- Same host or different hosts: a failure only between hosts points to the tunnel network
- MTU on the physical network. The overlay needs at least 1,600 bytes from end to end
- Firewall rule hits for the failing traffic
- Edge status and routing neighbors, when outside traffic fails

**Finished when:** The cause is shown by a test that fails before the fix and passes after it.

## 7. Prove recovery of the platform itself

Virtual machine backups exist, but nobody has rebuilt vCenter or NSX Manager.

**Ask:** "Review our recovery plan for vCenter, SDDC Manager and NSX. What has not been proven?"

**Provide:** Backup settings and locations, encryption passwords, versions, and the last restore test.

**A good review covers:**

- Backups are stored outside the environment they protect
- The same build is available for a restore, because versions must match
- Passwords for the backups are kept somewhere that does not depend on vCenter
- DNS, time and identity are available before the platform needs them
- Backups cannot be deleted with vSphere administrator rights

**Finished when:** vCenter and NSX Manager were restored in an isolated network, with the time recorded.

## 8. Leave VMware without losing security

Workloads move to another platform, but NSX rules, encryption and backup settings do not move with them.

**Ask:** "List the security controls these workloads have today, and what must replace each one."

**Provide:** Firewall rules, groups, encryption, snapshots, backup policies, load balancers and monitoring.

**A good review covers:**

- Each control has a replacement, or an accepted risk with an owner
- Firewall rules are translated from observed traffic, not copied line by line
- Load balancing, address translation and VPN on NSX Edge are included
- The old platform keeps security updates until the last workload leaves

**Finished when:** Each wave passes the same security tests before and after it moves.

## Before you share anything

Remove passwords, licence keys, host names, addresses and customer names from exports. Follow your organization’s rules on AI tools.

## Sources

- [Broadcom: questions about converting vSphere to VCF 9](https://blogs.vmware.com/cloud-foundation/2026/04/16/converging-vmware-vsphere-to-vmware-cloud-foundation-9-0-the-top-10-questions-answered/)
- [NSX firewall rule enforcement](https://techdocs.broadcom.com/us/en/vmware-cis/nsx/vmware-nsx/4-1/administration-guide/security/firewall-rule-enforcement.html)
- [Distributed firewall settings for VCF 5.2](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/security-and-compliance-configuration-for-vmware-cloud-foundation-5-2/securing-nsx-t-data-center/security-configurations-for-further-evaluation/configure-security-settings.html)
- [vDefend Firewall 4.2 guide](https://techdocs.broadcom.com/content/dam/broadcom/techdocs/us/en/pdf/security-and-load-balancing/vdefend/vdefend-firewall/vmware-vdefend-firewall-4-2.pdf), for the exclusion list
- [VCF security and compliance guidelines](https://github.com/vmware/vcf-security-and-compliance-guidelines)
- VMware security advisory VMSA-2026-0012.1 and knowledge article 459135, on the Broadcom support portal

## Related project

[vmware-migration-readiness](https://github.com/shankarajan/vmware-migration-readiness) finds migration blockers in an inventory export and plans the waves.

This is an independent project, not affiliated with or endorsed by Broadcom or VMware. Product names are trademarks of their owners.
