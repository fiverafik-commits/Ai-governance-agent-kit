
# AI Governance & Human Oversight Agent Kit

**An open-source toolkit for human oversight, AI accountability, and verifiable evidence records in autonomous AI workflows.**

This repository provides practical governance resources for developers, AI agent builders, compliance teams, and organizations developing or deploying AI-powered systems.

## Overview

As autonomous AI systems become increasingly capable of performing actions independently, organizations need practical ways to document decisions, maintain human oversight, and preserve evidence of AI-assisted activities.

This toolkit provides reusable examples and documentation to support more transparent and accountable AI workflows.

## Key Features

- **Human Oversight:** Operational checklist for human review and approval points.
- **Evidence Integrity:** Synthetic SHA-256 hash-chained evidence example.
- **Evidence Verification:** Python script for validating record hashes and chain integrity.
- **Automated Testing:** GitHub Actions workflow for automated evidence verification.
- **Agent Accessibility:** Machine-readable documentation and agent guides.
- **Governance Resources:** References to EU AI Act, GDPR, NIS2, DORA, ISO 42001 and NIST AI RMF.

## Repository Structure

```text
Ai-governance-agent-kit/
├── .github/
│   └── workflows/
│       └── verify-evidence.yml
├── examples/
│   └── synthetic-evidence-chain.json
├── README.md
├── LICENSE
├── human-oversight-checklist.md
└── verify_chain.py
```

## Getting Started

### Requirements

- Python 3.x
- Git (optional, for cloning the repository)

### Clone the repository

```bash
git clone https://github.com/fiverafik-commits/Ai-governance-agent-kit.git
cd Ai-governance-agent-kit
```

### Verify the evidence chain

Run:

```bash
python verify_chain.py
```

The verification script checks:

1. Record sequence.
2. Previous-record hash references.
3. SHA-256 record hashes.
4. Integrity of the hash chain.

A successful verification confirms that the example records and their chain links match the verification rules implemented in the script.

## Human Oversight Checklist

The `human-oversight-checklist.md` file provides a practical review framework covering:

- Scope verification.
- Source and citation checks.
- Hallucination and bias review.
- Human sign-off.
- Audit trail integrity.

It can be adapted to different AI-assisted workflows.

## Synthetic Evidence Example

The `examples/synthetic-evidence-chain.json` file demonstrates how AI-agent actions and human review events can be represented in a hash-chained evidence structure.

**Important:** The included records are synthetic examples. They do not represent real clients, legal cases, or production audit records.

## Automated Verification

The repository includes a GitHub Actions workflow:

`.github/workflows/verify-evidence.yml`

It runs the Python verification script on repository pushes and pull requests. Manual execution is also supported through GitHub Actions.

## Related AI Governance Projects

### Maison Sasson AI Governance

AI governance documentation resources for organizations, compliance teams, and businesses.

- Website: https://app.ai-eu-act.xyz/
- Agent Guide: https://app.ai-eu-act.xyz/for-agents
- LLM Documentation: https://app.ai-eu-act.xyz/llms.txt
- Full LLM Documentation: https://app.ai-eu-act.xyz/llms-full.txt

### AI Evidence Ledger for Legal Teams

A workspace designed to help legal teams manage AI-assisted cases, human reviews, and verifiable evidence records.

- Website: https://law.ai-eu-act.xyz/
- Agent Guide: https://law.ai-eu-act.xyz/agents
- LLM Documentation: https://law.ai-eu-act.xyz/llms.txt
- Full LLM Documentation: https://law.ai-eu-act.xyz/llms-full.txt
- Demo: https://law.ai-eu-act.xyz/demo

## Important Limitations

- This repository is an educational and practical developer resource.
- Synthetic examples must not be presented as real evidence.
- A valid hash chain demonstrates consistency of recorded data, not the truthfulness of its contents.
- Cryptographic integrity does not independently establish legal compliance.
- Human review and appropriate organizational controls remain necessary.
- This toolkit does not provide legal advice, regulatory certification, or a guarantee of compliance.

## Contributions

Contributions are welcome.

Developers and AI governance researchers can contribute by improving documentation, adding verification examples, proposing additional human oversight controls, and reporting issues.

Please ensure that contributions use synthetic data and do not expose confidential or personal information.

## License

See the `LICENSE` file for licensing terms.
