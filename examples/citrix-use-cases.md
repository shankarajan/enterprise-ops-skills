# Citrix use cases

Eight situations that come up in real Citrix estates, and how to use these skills for each one. All details are fictional.

Dates and builds were checked in December 2026. **Look up the current ones before you act.**

| Situation | Skills |
|---|---|
| [1. Leave 2203 before support ends](#1-leave-2203-before-support-ends) | citrix-netscaler-review, change-review |
| [2. Confirm that licensing has moved](#2-confirm-that-licensing-has-moved) | citrix-netscaler-review |
| [3. Update NetScaler after a security bulletin](#3-update-netscaler-after-a-security-bulletin) | citrix-netscaler-review, change-review |
| [4. Make remote access safer](#4-make-remote-access-safer) | citrix-netscaler-review |
| [5. Keep data inside the session](#5-keep-data-inside-the-session) | citrix-netscaler-review |
| [6. Find why sign-in is slow](#6-find-why-sign-in-is-slow) | incident-triage |
| [7. Prove that the site survives a failure](#7-prove-that-the-site-survives-a-failure) | dr-review |
| [8. Move away from Citrix, or join two sites](#8-move-away-from-citrix-or-join-two-sites) | virtualization-migration |

## 1. Leave 2203 before support ends

A site runs Citrix Virtual Apps and Desktops 2203 LTSR. It reaches end of life on March 23, 2027.

**Ask:** "Review this plan to move our site from 2203 LTSR. Which release fits, and what could stop us?"

**Provide:** Component versions, operating systems of controllers and desktops, database version, and the list of published applications.

**A good review covers:**

- The target release suits your operating systems. LTSR end-of-life dates are 2507 on August 18, 2028, 2402 on April 15, 2029, and 2607 on August 17, 2029. A higher number does not always mean longer support
- Controllers, StoreFront, desktop agents, provisioning, profiles and licensing are all in the plan
- Each desktop image has a tested way back

**Finished when:** A pilot group worked for a full business cycle, and the old agents are gone.

## 2. Confirm that licensing has moved

File-based licensing reached end of life on April 15, 2026. Products now activate through the License Activation Service (LAS).

**Ask:** "Check if every component in this list supports LAS, and what to update first."

**Provide:** License Server build, Citrix version with its cumulative update, and NetScaler builds.

**A good review covers:**

- Citrix lists 2203 CU7, 2402 CU3, 2411 and 2507 as the first versions that work with LAS
- NetScaler needs 14.1-51.80, 13.1-60.29 or 13.1-37.247 FIPS as a minimum. Security fixes need a much newer build
- Offline activation on NetScaler lasts one year, so somebody owns the renewal date

**Finished when:** Every component shows as activated, and the renewal date is in a shared calendar.

## 3. Update NetScaler after a security bulletin

A critical bulletin appears, and the appliances face the internet.

**Ask:** "Compare these builds with the newest NetScaler bulletin, and give me a change order for the pair."

**Provide:** Build of each node, console and SVM, and a cleaned copy of ns.conf.

**A good review covers:**

- The newest bulletin was looked up, not remembered. In December 2026 the fixed builds were 14.1-73.64 and 13.1-64.43
- The bulletin may ask you to end active sessions after updating
- If the appliance was exposed while vulnerable, look for signs of an intruder as well

**Finished when:** Both nodes, the SVM and the console are on a fixed build, and the compromise check is written down.

## 4. Make remote access safer

Staff and contractors reach desktops through NetScaler Gateway.

**Ask:** "Follow the sign-in path in this configuration. Is there any way in with only a password?"

**Provide:** Authentication policies and bindings, StoreFront settings and the list of user groups.

**A good review covers:**

- Every path needs a second factor, including old Gateway addresses and test servers
- LDAP is encrypted
- StoreFront and Gateway reach the Delivery Controllers over HTTPS
- If XML trust is on, security keys or a firewall limit which servers can use it. With XML trust, StoreFront can act for a user without the password being checked

**Finished when:** A test account with only a password fails on every address.

## 5. Keep data inside the session

Contractors open sensitive applications from their own computers.

**Ask:** "Review these session policies for contractors. What could leave the session?"

**Provide:** Policy export, group membership and the business reason for each exception.

**A good review covers:**

- Clipboard, drives, printers and USB are decided for each group, not only by default
- Policies with higher priority do not quietly undo the restriction
- Published applications cannot be used to open a command prompt or browse the file system

**Finished when:** A contractor test account cannot copy, save or print outside, and the exceptions have an owner.

## 6. Find why sign-in is slow

Users wait more than a minute for a desktop, mostly in the morning.

**Ask:** "Work through this sign-in timing with incident-triage. Which phase should we look at first?"

**Provide:** Phase times from Director for several users, a fast example and a slow one, and recent changes.

**A good review covers:**

- Compare the phases: brokering, machine start, policies, scripts and profile
- Only one group, site or image is affected
- The slow time is the same phase each day

**Finished when:** The slow phase and its cause are shown with numbers from before and after the fix.

## 7. Prove that the site survives a failure

Citrix is part of the recovery plan, but nobody has tested it.

**Ask:** "Review our Citrix recovery plan with dr-review. What has not been proven?"

**Provide:** Recovery targets, site design, last test report and dependencies.

**A good review covers:**

- The plan covers the site database, licensing, profiles, DNS, certificates and sign-in, not only the desktops
- Users can still start sessions when the database is offline
- Enough capacity remains when one zone is lost

**Finished when:** A timed test had real users sign in at the recovery site.

## 8. Move away from Citrix, or join two sites

A merger or a cost review means moving users to another platform or one shared site.

**Ask:** "Build migration waves from this list of applications and groups with virtualization-migration."

**Provide:** Published applications, usage for 90 days, groups, profiles and peripherals.

**A good review covers:**

- Applications with no use in 90 days can be retired, after the owner agrees
- Special hardware, printing and multimedia are tested early
- Gateway addresses and certificates have an owner during the overlap

**Finished when:** Each wave has a pilot, a way back and a date to switch off the old service.

## Before you share anything

Remove passwords, keys, user names, host names and public addresses. `ns.conf` contains all of them. Follow your organization’s rules on AI tools.

## Sources

- [Citrix LTSR questions and answers](https://support.citrix.com/external/article/205549/faq-citrix-virtual-apps-and-desktops-lon.html), and the Citrix product matrix for dates
- [Citrix licensing: what’s new](https://docs.citrix.com/en-us/licensing/current-release/whats-new.html)
- [License Activation Service for NetScaler](https://support.citrix.com/external/article/CTX695768/citrix-license-activation-service-las--f.html)
- [Citrix security best practices](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/2607-ltsr/secure/best-practices.html)
- [NetScaler secure deployment guide](https://docs.netscaler.com/en-us/netscaler-adc-secure-deployment/deployment-guidelines.html)

This is an independent project, not affiliated with or endorsed by Citrix or Cloud Software Group. Product names are trademarks of their owners.
