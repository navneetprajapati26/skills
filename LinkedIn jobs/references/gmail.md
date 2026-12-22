# Gmail operations

Use the authenticated connector and onboarding fallback rules. Verify capabilities for this step. Never use CC or BCC. One intended recipient per message. Respect sending limits independently of discovery limits.

## Scope

Filter by exact verified company, recipient type and optional maximum across the run. A bare send or followup covers all eligible records in the current authorized campaign. Clarify unclear campaign boundaries. Order by due date then stable ID. Count attempts against the limit, including uncertain results.

- preview renders proposed messages and reasons for exclusions without side effects.
- draft creates or updates one matching Gmail draft per eligible recipient. Verify Draft ID and contents and record Drafted. Never duplicate an existing draft or overwrite manual edits without approval. Reuse that draft on authorized send.
- test sends one sample exclusively to the verified authenticated user's own address. Use fictional recipient data, no real thread or campaign row. Verify in Sent and log as test only.
- failed lists errors and safe next actions without retrying. reconcile compares ledger, Sent, drafts and threads, repairs verified mismatches and reports unresolved rows without sending.
- send authorizes initial sends only. followup follows threads.md and uses the same transaction below. replies updates outcomes only.

## Eligibility and recovery

1. Read Settings, Contacts, Emails, Jobs, active Templates and relevant activity from Sheets. Match all aliases by contact ID, canonical profile and trimmed case-insensitive email, regardless of company or posting. Check both contact and ledger statuses. Suppress Do Not Contact, Rejected, Unsubscribed, Bounced, invalid or unverified work addresses, exclusions, uncertain identities and prior genuine responses. Review similar LinkedIn outreach and avoid repeating requests.
2. Inspect Gmail Sent and drafts by exact address, sender, IDs and job context, including independent conversations and bounces. Check recipient and chronology, never rely on subject alone. If Gmail proves delivery to Sent, backfill actual evidence and skip duplicate action. Never downgrade Sent on a negative search. Review unrelated or ambiguous prior contact manually. Check replies before follow-ups.
3. For initial mail, any Sent blocks another initial. Not Sent or Ready can proceed after checks. For a new verified contact create one Ready record after confirming no history. Drafted requires matching draft reuse. Missing, Sending or Unknown requires reconciliation first. A missing search result alone cannot prove failure. Failed requires a diagnosed and resolved error, definitive non-send evidence and fresh authorization. Never retry uncertain outcomes. Apply equivalent checks to each follow-up ordinal and count prior manual sends.
4. Compose using personalization.md. Validate recipient, subject without newlines, body, scope, length, links and approved attachment. Attach the latest approved PDF only when enabled. Verify upload before claiming attachment and check sent MIME or UI evidence afterward. If required PDF or attachment capability fails, stop that item. Never silently omit it. Use escaped HTML if supported, otherwise plain text.

## Single-writer transaction

Require reliable Sheets read/write access and one exclusive writer per tracker for drafts, tests and sends. Use host serialization or an atomic exclusive lease when supported. A Sheets read followed by a write cannot guarantee exclusion. If exclusivity cannot be established, pause dispatch. Never steal stale reservations. Reconcile interrupted runs first.

- Within the exclusive section refresh relevant rows, preferences, Gmail history and thread immediately before action. Stop on any conflict. Reserve a unique attempt ID in the existing or newly allocated Email Record ID, keyed by person and initial or follow-up ordinal. Set the applicable status to Sending for sends, preserving initial Sent for follow-ups. For draft creation record pending activity, for tests reserve only in Activity Log. Read back ownership and status before calling Gmail once. Preview bypasses this entire transaction.
- Verify the authenticated sender, recipient, actual Sent copy, timestamp, thread and message identifiers. Record only observed IDs. Mark unavailable evidence for review. If uncertain set Unknown, log error and halt. Confirmed non-send becomes Failed with Last Error. Stop on service limits.
- Immediately save Sent, actual dates, Gmail IDs, template name/version, personalized line, subject, recipient snapshot, attachment evidence and last update. Initialize count zero, Follow-up Required and Pending with next date per threads.md or Disabled. For follow-ups update only their corresponding fields and preserve original metadata. Mirror and read back before continuing.
- If Gmail succeeds but Sheets fails, stop all sending. Keep private recovery evidence outside this repository. On restart reconcile the outstanding reservation against Gmail and repair the same row before any further dispatch. Never replay a send as a way to repair tracking.

The optional offline dispatch model in scripts/policy.py describes the connector sequence. Apply it through native tools. Its port represents verified host capabilities, not a bundled network client. Supply a reconciled normalized row only after the above checks. History must match the specific initial or follow-up ordinal. Reserve writes and verifies Sending. Record persists both ledger and contact evidence. On exceptions stop and reconcile.
