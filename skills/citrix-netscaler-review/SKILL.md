---
name: citrix-netscaler-review
description: Reviews Citrix Virtual Apps and Desktops and NetScaler ADC or Gateway for outdated builds, weak TLS, exposed management, sign-in gaps and open session policies. Use when asked to review ns.conf, a NetScaler upgrade, or a Citrix design or migration.
---

# Citrix and NetScaler review

NetScaler faces the internet and Citrix opens the inside. Review them as one path, from the remote user to the desktop.

## Before you start

Ask for a copy of ns.conf with passwords and keys removed, the build of every appliance, the Citrix versions, and a sketch of the sign-in flow. Do not connect to the appliance. If a secret is included, say so without repeating it.

## Check

1. **Build.** Compare every appliance with the newest vendor bulletin. Look it up. Do not rely on memory. Include both nodes of a pair, the SDX management service and NetScaler Console.
2. **Earlier compromise.** If a build was vulnerable while exposed, updating is not enough. List the checks and session clean-up that the bulletin asks for.
3. **Management.** The console answers only on an administration network, over HTTPS. Flag management enabled on other addresses.
4. **TLS.** Old protocol versions are off, and a chosen cipher group is bound. If a setting is absent from the file, call it unknown, not safe. Check SSL profiles too.
5. **Sign-in.** Remote access needs multifactor authentication, and LDAP is encrypted. Follow the policy bindings to confirm that no path skips a factor.
6. **Behind the gateway.** StoreFront and Delivery Controllers use HTTPS, service accounts are limited, and the virtual desktop agents are supported versions.
7. **Session policies.** Clipboard, drive, printer and USB sharing are off unless a group needs them. Stated defaults are not evidence.
8. **Records.** Logs go to another system, and clocks are synchronized.
9. **Availability.** Failover was tested, and the certificate, licence and build match on both nodes.

## Adjust to the situation

- **Upgrade:** compare the saved configuration before and after, and read the release notes for removed features.
- **Migration to another platform:** list every virtual server, policy and certificate, and mark those with no traffic as candidates for removal.
- **After a security alert:** begin with exposure and signs of compromise, and leave hardening for later.

## Report

Start with a verdict: **Update now**, **Fix before the next audit** or **In good order**. List findings by risk, each with the configuration line or its absence, and the fix. Then give a change order that starts with the secondary node and includes a way back. State which bulletin you compared with, its date, and what you could not see.
