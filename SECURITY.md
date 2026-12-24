# Security Policy

## About This Project

This repository contains Markdown skill files and knowledge base documents for commercial real estate analysis. It also holds a few small calculators written in standard-library Python (`scripts/cre_calc.py`, `scripts/jv_waterfall.py`, `tools/leasing/lease_economics.py`) that run offline only when you run them. The `aicn-cre-market-data` plugin includes a Python script that makes network requests to U.S. government websites; see [PRIVACY.md](PRIVACY.md). There are no API endpoints, no databases, and no user authentication.

## Reporting a Vulnerability

If you discover a security concern related to this project — for example, sensitive data accidentally committed, or a link that redirects to a malicious site — please report it by emailing:

**ahacker@theaiconsultingnetwork.com**

You will receive a response within 48 hours. If the issue is confirmed, a fix will be published and credited to the reporter (unless anonymity is requested).

## Scope

Since this project is almost entirely Markdown documentation, the attack surface is limited to:

- Malicious links embedded in skill files
- Sensitive data accidentally included in sample templates
- Phishing or impersonation concerns
- The Python tools: file writes outside a path you chose, unexpected network access, or a key appearing in output

If you find any of the above, please report it.
