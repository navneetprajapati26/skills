# Tracker schema

## Contacts

Contact ID, Full Name, First Name, Designation, Company Name, Work Email, LinkedIn Profile URL, Contact Type, Connection Request Status, Connection Request Date, Connection Accepted Date, Date Collected, Email Source, Email Lookup Status, Job URL, Referral Message Status, Referral Message Date, Referral Job URL, Message Channel, Resume Attachment Status, Initial Email Status, Initial Email Sent Date, Follow-up Status, Follow-up Sent Date, Reply Status, Last Updated, Notes

## Jobs

Job ID, Company, Job Title, Job URL, Location, Job Description Summary, Required Skills, Required Experience, Posted Date, Application Date, Application Status, Related Contacts, Next Action, Notes

## Emails

Email Record ID, Contact ID, Full Name, Work Email, Company, Designation, Contact Type, Job Title, Job URL, Template Name, Template Version, Personalized Company Line, Email Subject, Initial Email Status, Initial Email Sent Date, Gmail Message ID, Gmail Thread ID, Resume Attachment Status, Follow-up Required, Follow-up Status, Follow-up Count, Next Follow-up Date, Last Follow-up Sent Date, Follow-up Gmail Message ID, Reply Status, Reply Received Date, Reply Classification, Last Reply Checked, Next Action, Last Error, Last Updated

## Templates

Template ID, Template Name, Recipient Type, Subject, Email Body, Signature, Active, Version, Last Modified, Notes

## Settings

Setting Name, Setting Value, Description, Last Updated

## Activity Log

Timestamp, Action, Contact ID, Company, Job ID, Result, Error, Next Action

## Read and write protocol

On setup inspect tabs, header rows, filters, formulas and populated ranges. Match trimmed case-insensitive names per tab. Map legacy Jobs Role → Job Title and Next step → Next Action. Keep Local date and Posting age separately. Map Contacts Company → Company Name, Request status → Connection Request Status, Lookup status → Email Lookup Status, Referral status → Referral Message Status and Sent time → Referral Message Date. Preserve legacy A:H and A:O order where present. Never write by position. Resolve conflicting mappings before editing.

Append missing tabs and headers in unused space only. Also retain Related jobs, Company source, Checked date and a separate Outreach Status on Contacts, Reply Summary, Draft ID and Attempt ID on Emails. Use Activity Log for attempts, message history and errors. Preserve existing rows, formulas and formatting. Freeze headers, add filters, set widths and timezone-aware dates, status dropdowns and conditional colors for sent, due, blocked and failed where supported. Seed missing templates per personalization.md. Read back changes. Store literal text safely, never spreadsheet formulas from external content.

Batch read all relevant rows including hidden ones. Index stable UUIDs for contacts and email records, canonical profile URLs, normalized work addresses, job IDs and employer aliases. Preserve IDs across moves and merge matches logically across employers and jobs. Flag conflicting identities. Use verified LinkedIn job IDs. Cache company and job context per run. Recheck live target records before writes, update only changed cells, mirror email outcomes to Contacts, append timestamped activity and verify saved values. Use local time with timezone. Persist run scope, remaining caps and last verified step. Reconcile incomplete operations before resuming. Never treat chat history as campaign state.

## Report

After each operation give the authorized tracker link if available and verified counts for relevant actions, separating attempts, failures, skips, duplicates, pending work and blockers. Include jobs discovered, prior/new applications, companies, contacts, invitations, referral messages, LinkedIn attachments, emails collected per provider, deferred lookups, initial sends, follow-ups, replies, interviews and verified rows. Preview reports estimates only.

For status recompute from current records, deduplicating by job, contact and email ID. Email status limits output to mail. Show periods and numerator/denominator. Use responding applied jobs / confirmed applications, genuine replying threads / confirmed initial sends, responding referral recipients / verified referral requests and applied jobs with interviews / confirmed applications. Compare email reply rates by recipient category and template version with sample sizes. List companies with due eligible follow-ups. Use explicit outcome evidence and linked activity only. Mark unknown coverage or zero denominators unavailable.
