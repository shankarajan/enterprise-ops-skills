---
name: certificate-readiness
description: Reviews TLS certificates for expiry, missing owners and manual renewal against the public limits of 100 days from March 15, 2027 and 47 days from March 15, 2029. Use when asked about certificate expiry, 47-day certificates, or renewal automation.
---

# Certificate readiness

Find the certificates that depend on someone remembering.

## Before you start

Ask for an export with name, issuer, issue and expiry dates, owner and renewal method. Do not ask for private keys. Refuse them if offered.

## Check

1. **Urgent.** Expired, or expiring within 30 days.
2. **Public or internal.** The public limits apply only to certificates from public authorities. Internal ones follow company policy.
3. **Limits.** Public certificates may last 200 days if issued from March 15, 2026, 100 days from March 15, 2027 and 47 days from March 15, 2029. Domain checks can be reused for 10 days from 2029.
4. **Method.** For each manual renewal, find out if the product supports ACME, a managed certificate or an API. If not, consider a proxy in front of it.
5. **Installation.** Renewed is not installed. Check that monitoring reads what the server presents.
6. **Pinning.** Find apps and partners that pin a certificate. They break at every renewal.
7. **Forgotten places.** Ask about VPN gateways, load balancers, mail, phone systems, SSO signing and partner links.

## Report

Start with what expires first. Then give a table with certificate, owner, method, automation option and effort. Show the number of manual renewals a year at 200, 100 and 47 days, with the arithmetic. State what the export did not include.
