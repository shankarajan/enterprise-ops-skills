---
name: virtualization-migration
description: Plans and reviews virtual machine migrations between VMware vSphere, Nutanix AHV, Hyper-V and public cloud. Use when asked to assess, plan, sequence or cut over a hypervisor or data center migration.
---

# Virtualization migration

Most migration failures come from dependencies and rollback, not from copying disks.

## Before you start

Ask for an inventory export and performance history that covers a busy period, such as month end. Do not size from allocated CPU and memory alone.

## Work through

1. **Inventory.** Operating system, firmware type, disks, network adapters, snapshots, owner and business criticality.
2. **Blockers.** Raw device mappings, shared disks, guest clustering, passthrough devices such as GPUs and USB, virtual TPM and encryption, unsupported guest systems, and licenses tied to hardware or host.
3. **Hidden ties.** Backup agents, monitoring, hard-coded addresses, affinity rules, and automation that calls the old platform's API.
4. **Target.** Confirm guest support in the current vendor compatibility list. Do not rely on memory for version support.
5. **Waves.** Group systems that talk to each other. Start with a low-risk pilot that still tests every migration method.
6. **Drivers and network.** Install target drivers before cutover where the platform needs them. Record addresses, since a changed adapter can lose its static configuration.
7. **Cutover.** Final sync, stop the source, start the target, validate, then get the owner's sign-off.
8. **Rollback.** Keep the source powered off and unchanged until an agreed date. Say how data written after cutover would be handled.

## Report

Give a wave plan with entry and exit criteria, a blocker list with owners, and a runbook for each migration method. Separate facts from the inventory from your assumptions.
