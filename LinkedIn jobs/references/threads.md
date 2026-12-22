# Replies and follow-ups

For replies scan every confirmed initial in scope. For followup scan due rows and perform the same check again just before dispatch. Locate the original Gmail Thread ID, verify original message, sender, recipient and dates. If unavailable or inconsistent flag Needs manual review and skip. Check related delivery notices and separate replies too. Ignore the user's sent mail and aliases for reply classification, but count their prior follow-ups. Read all subsequent messages, preserving earlier stop signals.

Classify verified inbound messages from the recipient after initial send as Interested, Requested resume, Requested additional information, Referral provided, Interview invitation, Application link provided, Position closed, Rejected, Unsubscribed or Other. Any genuine response stops automation. Use Needs manual review for uncertainty and hold. Detect Delivery failed from matched system notices and mark Bounced. Suppress rejection, bounce and opt-out across linked records. Automatic acknowledgement alone is not a genuine reply. Out of office pauses until a verified return date or manual review. Never auto-reply.

Record Reply Status, Reply Received Date, Reply Classification, short factual Reply Summary, Next Action and Last Reply Checked, even recording checks without replies. Sync Contacts and log changes. Preview computes only.

## Due check

Default to one follow-up five business days after verified initial send, excluding weekends and configured holidays in tracker time. No scheduling or repeat attachment by default. Persist user changes to interval and units, maximum, recipient types and exclusions. Recompute eligibility after preference changes.

Require initial Sent, Follow-up Required, eligible type, no suppression or unresolved send, count below maximum and Next Follow-up Date reached. Hold missing or conflicting dates and counts for reconciliation. A prior Sent follow-up counts toward the maximum. For additional authorized rounds calculate from the last verified send. Use the active followup template and Gmail transaction, replying in the original thread to the verified external recipient only. Never start a new conversation or send an initial here.

After verification set Follow-up Status Sent, increment count once per unique follow-up message ID, save Last Follow-up Sent Date, Follow-up Gmail Message ID and Last Updated. Mirror Follow-up Sent Date to Contacts. Log each ordinal. Set next due date only if another round is allowed, otherwise clear it and mark Follow-up Required false.
