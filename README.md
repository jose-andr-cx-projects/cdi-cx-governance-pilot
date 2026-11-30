# CDI CX Communication Governance Pilot

Status: experimental, synthetic only. Not approved for operational deployment.

Purpose: test whether common communication intent and CX rules can be governed once and reused in Qualtrics closed-loop feedback. Start with Contact Centre, not the entire organisation.

Parent reference: https://github.com/jose-andr-cx-projects/cx-communication-governance (GitHub staging reference, not a verified live Bitbucket mirror).

## Stakeholder engagement
[Needs-led engagement and Miro journey](delivery/stakeholder-engagement.md): existing brief sufficient; no further discovery workshop. Pause pilot configuration until approved historical response patterns arrive, then progressively design and validate.

## Start here
1. Read [meeting outcomes](evidence/meeting-summary.md) and [actions](delivery/next-steps.md).
2. Review [provisional rules](quality/business-rules.md) and [communication definitions](communications/intents.json).
3. Run `python3 scripts/pilot.py` and `python3 -m unittest discover -s tests` from the repository root.
4. Open generated HTML in outputs/ locally. Follow [manual test protocol](tests/test-plan.md).
5. Record findings in tests/results/; review changes before any implementation.

No external services, credentials, or AI calls are needed. Generated HTML is a mock, not Figma-approved or validated in Qualtrics. Never send it to customers without organisational approval.
