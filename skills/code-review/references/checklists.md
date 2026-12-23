# Code Review Checklists

Use these checklists in a fresh, read-only review context. Every finding must cite `file:line`, a concrete failure scenario or spec mismatch, and a clear fix.

## Severity Definitions

- **Blocker:** correctness bug, data loss/corruption risk, security vulnerability, broken build/test, or unmet core acceptance criterion. Must be fixed before merge.
- **Major:** missing edge-case handling, missing test for a key requirement, significant scope creep, or maintainability hazard that will bite soon. Fix before merge unless explicitly waived.
- **Minor:** localized clarity issue, weak naming, or small test gap.
- **Nit:** optional style or wording suggestion (never blocks approval).

---

## Stage 1: Spec & Acceptance Checklist

1. **Ticket / Plan Alignment**
   - Does the diff implement what the ticket or plan actually asked for, with nothing missing and nothing silently added?
   - Are cited architecture/design decisions respected without undocumented deviations?
2. **Acceptance Criteria Verification**
   - Trace each acceptance criterion in the actual code (not just commit messages or PR descriptions).
   - Confirm each criterion has automated test coverage or an explicit, justified entry in **Not verified**.
3. **Contracts & Interfaces**
   - Are public APIs, schemas, CLI flags, and UI states consistent with documented contracts?
   - Are error messages actionable and free of internal stack traces or leaked details?
4. **Scope Hygiene**
   - No unrelated file edits, drive-by reformatting, dead code, commented-out blocks, or leftover debug logs.
   - New dependencies or config changes were explicitly approved.

---

## Stage 2: Adversarial Failure-Mode Checklist

Assume inputs are hostile, networks fail mid-request, and processes crash between any two lines.

1. **Crash & Mid-Write Interruption**
   - If the process crashes halfway through a multi-step write (DB + storage, file write, external API + local state), is state recoverable or atomic?
   - Are file writes atomic (write temp + rename) where partial files would corrupt state?
2. **Offline, Timeout & Session Lifecycle**
   - What happens when the network drops, times out, or returns `429`/`5xx`?
   - What happens if an auth session expires or is revoked mid-operation? Does it fail closed without looping or leaking cached data?
3. **Stale & Cross-User State**
   - On account switch, logout, or multi-tenant requests, can previous user/tenant data leak through caches, singletons, or local storage?
   - Are optimistic updates rolled back cleanly on server rejection?
4. **Concurrency & Idempotency**
   - What happens if the same action fires twice concurrently (double-click, retry, webhook redelivery)?
   - Are read-modify-write sequences protected against lost updates?
5. **Duplicated Decision Logic**
   - Is a permission check, validation rule, or state transition duplicated in two places where they can drift?
6. **Boundary & Malformed Inputs**
   - Empty collections, null/undefined, extreme lengths, timezone/DST edges, Unicode, and unexpected enum values.

---

## Security Review Checklist

Mandatory whenever a diff touches auth, tokens, secrets, migrations, access rules/RLS, server endpoints, hooks, CI workflows, or sensitive local storage.

1. **Authentication & Authorization**
   - Every protected endpoint, action, or query enforces authentication AND object-level authorization server-side (never trusting client-supplied IDs or roles alone).
   - Row-level security (RLS) or access rules cover `SELECT`, `INSERT`, `UPDATE`, and `DELETE` with no unintended public/wildcard fallback.
2. **Secrets, Tokens & PII**
   - No hardcoded API keys, credentials, private URLs, or tokens in code, tests, or fixtures.
   - Secrets and PII are excluded from logs, error responses, analytics, and URL query strings.
3. **Input Validation & Injection**
   - Parameterized queries only (no string-interpolated SQL/shell/HTML).
   - File paths are normalized and confined to allowed roots (no path traversal).
   - Untrusted external data (webhooks, user text, URLs) is validated and sanitized at the boundary.
4. **Migrations & Destructive Operations**
   - Schema migrations are reversible or safely staged; destructive drops/backfills are guarded and do not lock hot tables unexpectedly.
5. **Hooks, CI & Supply Chain**
   - Git hooks and CI workflows do not execute untrusted PR input (e.g., unquoted branch names, PR titles, or commit messages interpolated into shell commands).
   - Third-party actions/packages are pinned and minimal.
6. **Sensitive Client / Local Storage**
   - Tokens or sensitive user data stored locally use appropriate secure storage, minimal lifetime, and are wiped completely on logout/revocation.

---

## Output Template

```markdown
### Review Verdict: [Approve | Request Changes]
**Stages run:** Stage 1 (Spec) | Stage 2 (Adversarial) | Security

#### Findings
- **[Blocker] `path/to/file.ext:42`:** <what is wrong and failure scenario>. **Fix:** <concrete change>.
- **[Major] `path/to/file.ext:88`:** ...

#### Checked & Clean
- <1-3 brief bullets confirming key areas inspected with no issues>
```
