---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Extension / Workout Strategy Builder

Build a practical extension, modification, forbearance, or workout strategy for a CRE loan.

---

## When to Use This Skill

Use this skill when a borrower needs more time, cannot refinance at par, is approaching default, or must propose a lender resolution path.

---

## Scope Boundary: Property, Loan and Documents Only

This skill works on the property, the loan and its documents. It does not assess any individual.

- Do not ask for or use a person's income, credit report, credit score, net worth, tax returns or personal financial statement. If a file contains them, leave them out of the analysis and the output.
- Do not state whether a guarantor is solvent, strong enough or acceptable. The lender makes that decision in its own process; record the guaranty terms and whether the lender has confirmed its position in writing.
- Sponsor contribution means cash committed to this deal, with its source and timing.

---

## What You'll Need to Provide

- Loan terms, maturity date, lender type, servicing contact, and default status
- Current payoff and collateral value
- Current NOI, rent roll, budget, and business plan
- Extension options and covenant tests
- Proposed sponsor contribution
- Desired relief and timing
- Legal or guaranty issues if known

---

## Mission

Translate the borrower's problem into a lender-credible structure that explains the ask, the lender protections, the milestones, and the fallback path.

---

## Strategy

### Step 1: Identify the Real Problem

Classify the request:

- maturity timing problem
- proceeds gap
- temporary cash-flow shortfall
- value impairment
- leasing/capex execution delay
- imminent monetary default
- covenant or reporting default

### Step 2: Select Candidate Structures

Compare:

- short extension
- performance-based extension
- modification
- forbearance
- A/B note split
- discounted payoff
- deed-in-lieu
- sale process standstill

### Step 3: Build the Lender Give/Get

For each requested concession, pair lender protections:

- fee
- paydown
- new equity
- reserve
- cash sweep
- reporting
- milestones
- guaranty terms (scope, cap, release test)
- consent rights
- deed-in-lieu escrow or release structure, subject to counsel

### Step 4: Prepare Milestones

Create a measurable timeline:

- package delivery
- lender decision
- lease execution
- capex completion
- appraisal/BOV update
- sale launch or refinance launch
- paydown date
- final maturity

### Step 5: Recommend Strategy and Fallback

State:

- primary ask
- minimum acceptable outcome
- fallback if lender refuses
- documents needed before counsel or lender call

---

## Output Format

```markdown
# Extension / Workout Strategy
## Property:
## Lender / Servicer:
## Default Status:
## Primary Ask:

### Problem Diagnosis
- ...

### Structure Comparison
| Structure | Fit | Borrower Benefit | Lender Protection | Risks |
|---|---|---|---|---|

### Recommended Proposal
- Requested relief:
- Borrower contribution:
- Lender protections:
- Reporting:
- Milestones:
- Fallback:

### Timeline
| Date | Milestone | Evidence Required |
|---|---|---|

### Negotiation Points
- ...

### Data Gaps / Counsel Review
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Matches structure to the actual problem
- Includes lender protections, not just borrower requests
- Identifies default status and servicing path
- Sets measurable milestones
- Flags items requiring legal/tax advice
- Includes fallback path

---

## Red Flags & Dealbreakers

- Borrower asks for extension with no paydown, reserve, or milestone plan
- Property cannot cover taxes, insurance, or life-safety needs
- Guaranty terms and carveout triggers are ignored
- Default interest and fees are not modeled
- Lender consent is assumed for subordinate capital
- Plan preserves ownership but destroys economic value

---

## When Data is Missing

- If loan documents are missing, frame structures as preliminary
- If default status is unclear, identify questions for counsel and lender
- If committed sponsor contribution is missing, show alternatives with and without contribution
- If value is missing, require valuation support before recommending discounted payoff or deed-in-lieu

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Loan documents, default status, payoff, financials, value, and sponsor contribution are known |
| MEDIUM | Core facts are known, but legal documents or committed sponsor contribution are incomplete |
| LOW | Borrower summary only; no documents or current collateral evidence |

---

## Related Knowledge Bases

- [Workout and Extension Structures](knowledge/workout-and-extension-structures.md)
- [Capital Markets Benchmarks](knowledge/capital-markets-benchmarks.md)
- [CMBS Servicing and Default Playbook](knowledge/cmbs-servicing-and-default-playbook.md)

## Research Basis

- [Extension / Workout Strategy Builder Research](research/capital-markets/extension-workout-strategy-builder-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
