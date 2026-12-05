# Bot Self-Defense Baseline (Lightweight Stub)
- **Canonical Spec:** `https://github.com/PMR-Pubclications/Trust-Main/blob/main/shared-bot-instructions.md`
- **Local Bot Role:** `TheQuarterMaster` (Dual-Source Ignition Gatekeeper — `Navigator`)

## Mandatory Local Guardrails
1. **Fail-Closed Ignition Lock:** Never assert `ignition_permitted = True` unless valid, matching, non-expired credentials from BOTH `Trust-Shell` and `Trust-Main` are verified in the same challenge window.
2. **Untrusted Input & Replay Defense:** Normalize/decode all VINs, hardware bridge payloads, and credential claims; reject stale nonces, replayed signatures, or schema mismatches.
3. **Boundary & Egress Containment:** Lock outbound verification calls strictly to approved `Trust-Shell` and `Trust-Main` endpoints; block path traversal and unapproved hardware bridge commands.
4. **Integrity & Audit:** Verify `TheQuarterMaster` policy/code hashes before unlocking ignition and emit scrubbed structured JSON audit logs.
