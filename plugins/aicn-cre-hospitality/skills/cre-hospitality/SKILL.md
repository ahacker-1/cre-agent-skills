---
name: cre-hospitality
description: "CRE Hospitality analysis suite - 5 specialist skills for U.S. hotel benchmark report reading, USALI operating statements, underwriting with NOI after reserve, franchise and management agreement review with PIP analysis, and hotel financing fit."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Hospitality Suite

You have access to 5 specialist hospitality skills for U.S. hotel analysis. They work at the hotel, agreement, and deal level and leave decisions to a human. Short-term rentals and casinos are out of scope.

## Available Skills

| Skill | File | Use When |
|---|---|---|
| Hotel Market and STR Report Reader | `skills/hotel-market-and-str-report-reader.md` | User has a benchmark report or market study and needs KPI and index checks, comp set tests, seasonality, and the base period for underwriting |
| Hotel Operating Statement Analyst | `skills/hotel-operating-statement-analyst.md` | User needs a hotel P&L rebuilt in USALI order, fee and reserve checks, and GOP, EBITDA, and EBITDA less replacement reserve |
| Hotel Underwriting Model Builder | `skills/hotel-underwriting-model-builder.md` | User needs a hotel model from rooms revenue to NOI after reserve, value, debt sizing, and levered return with exit on forward NOI |
| Hotel Franchise and Management Agreement Reviewer | `skills/hotel-franchise-and-management-agreement-reviewer.md` | User needs agreement abstracts, fee drag, PIP analysis, sale and foreclosure mapping, and issue ranking (not legal advice) |
| Hotel Financing Fit | `skills/hotel-financing-fit.md` | User needs lender-lane fit, sizing on lender NCF, reserves, and structure requirements for a hotel loan |

## How to Use

1. Read the user's request to determine which hospitality skill is needed.
2. Load the full skill file, for example: `Read skills/hotel-underwriting-model-builder.md`.
3. Load relevant knowledge files when the skill asks for them.
4. Follow the Strategy steps exactly.
5. Produce output in the specified format.
6. Run Quality Checks before delivering results.

For deeper analysis, load knowledge bases:

- `knowledge/hotel-operating-metrics-and-usali.md` - KPI and index formulas, USALI statement ladder and 12th edition changes, NOI definitions (which is capped, which is sized to debt), fee and reserve ranges, ramp-up, per-key references
- `knowledge/hotel-lender-criteria.md` - hotel lender lanes, sizing tests, rating agency conventions, SBA eligibility points, reserves, ground leases, dated credit context
- `knowledge/underwriting-calc.md` - canonical CRE formulas

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Quick Reference

**Hotel Market and STR Report Reader** - Definitions, index identity RGI = MPI x ARI / 100, comp set tests, source of share, seasonality, supply, TTM base and bridge to Year 1.

**Hotel Operating Statement Analyst** - USALI mapping, departmental view, undistributed costs, fee and reserve checks, bridge from reported to underwritten, three profit lines.

**Hotel Underwriting Model Builder** - Value on forward EBITDA less replacement reserve, debt on trailing lender NCF, exit on year-after-hold NOI, PIP displacement, sensitivities, worked synthetic example.

**Hotel Franchise and Management Agreement Reviewer** - Franchise and management abstracts, fee drag, liquidated damages formula, PIP return test, sale and foreclosure map, lender conditions.

**Hotel Financing Fit** - Hotel classification, lender NCF, LTV, DSCR, and debt yield tests per lane, structure and reserves, PIP and franchise gate, verdict classes.

**Conventions to keep in every answer:** state which NOI each number uses (value: forward EBITDA less replacement reserve; debt: trailing lender NCF after management fee and reserve), use revenue-weighted ADR, and exit on forward NOI. STR / CoStar report data is licensed; use only data the user is entitled to use.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
