---
name: gpu-platform-review
description: Reviews GPU clusters for weak isolation between teams, unsafe sharing, privileged containers and outdated NVIDIA components. Use when asked to review a GPU or AI training platform, GPU sharing, or a Kubernetes cluster with GPUs.
---

# GPU platform review

Assume one tenant is hostile, then see how far they get.

## Before you start

Ask for a read-only export of nodes and pods, component versions, and who the tenants are. Exports can contain secrets, so ask for them to be removed.

## Check

1. **Tenants.** Who shares hardware, and whether they may see each other’s data. This decides everything below.
2. **Sharing method.** Time-slicing gives no memory or fault isolation. Multi-Instance GPU separates memory in hardware. Whole nodes separate the most.
3. **Container escape.** Look for privileged containers, host paths, host namespaces and root users.
4. **Scheduler bypass.** Look for NVIDIA_VISIBLE_DEVICES set without a GPU limit.
5. **Versions.** Compare the driver, Container Toolkit and GPU Operator with the latest NVIDIA security bulletin. Look it up. Do not rely on memory.
6. **Images.** Pinned to a digest, scanned, and from a known registry.
7. **Models and data.** Access to model files is logged. Formats that can run code on loading, such as pickle, are not trusted.
8. **Outside Kubernetes.** Management controllers and the network between nodes are isolated.

## Report

Start with whether the current tenants can safely share this platform. Then list findings by risk with the workload, the evidence and the fix. Say which bulletin you compared with and its date. List what needs hands-on access to confirm.
