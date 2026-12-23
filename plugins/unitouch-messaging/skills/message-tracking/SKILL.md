---
name: message-tracking
description: Look up UniTouch SMS, email and WhatsApp history, receipts and read events. For ambiguous references, ask the user to identify the message before reporting a status.
---

# Message tracking

- **Keep recipient filters private.** Pass the full phone or email only to the tool. In every reply, including headings and zero-result summaries, use `recipientMasked` or omit the address. For an empty phone search say “No records for the number ending in 1234” using only the last four digits. Never copy the full filter from the question.

- If the user mentions multiple possibilities or cannot recall the time, **stop and ask which message**. Ask for a message ID, a time range or the last four digits. Do this even if they also say “just now” and only one record appears in the default window. Never present the latest result as their message.
- For example, for “Did that WhatsApp arrive? I have several candidates,” ask “Which message do you mean? I can list masked candidates.” If they request a list, show masked candidates and wait for their choice.
- For a specific message, use `cpass_delivery_get`. Stay within the requested channel and app even when the result is unknown. For a clear follow-up, reuse the reference from this conversation. Supply exactly one of `operationId`, `draftId`, or `appRef` with `messageId`. Without a reference, ask for it or offer to search the selected app's history.
- If history is empty or a receipt is missing, lead with “Delivery is unknown” in the user’s language. State the search scope and ask for the message ID. Never infer non-receipt, failure or delivery from missing records.
- Report the platform's acceptance and the delivery state separately. `PROVIDER_SUBMITTED` means the provider accepted the submission. For SMS and email, report delivery only for `DELIVERED`. If the outcome is uncertain, continue using the original reference.
- To list or search records, use `cpass_message_history_list` for one authorized app. Resolve its `appRef` with `cpass_capabilities_get` if necessary. Set `channel` to `SMS`, `EMAIL` or `WA` for a single channel. Defaults are the past seven days, page 1 and 10 records. Use ISO 8601 timestamps with a timezone for custom ranges of up to 90 days. Apply recipient or delivery-status filters when requested. Recipients in the results are masked.

Single-message status requires `cpass.read`. History also requires `cpass.history.read`. If authorization is needed, have the user approve the requested lookup scope in their host and keep the original app, references, and filters.

## WhatsApp

- Use the full `WA:` reference for WhatsApp. Only single-recipient utility notifications from authorized apps are available. Batch tasks and mixed sends are excluded. If requested, use `terminalStatus` (PENDING_RECEIPT, SENT, DELIVERED, READ, REPLIED or FAILED) for WhatsApp history. Omit numeric `deliveryStatus` for WhatsApp. For a known message ID, prefer the exact lookup over a date-limited history search.
- Report WhatsApp SENT as sent with delivery unconfirmed. DELIVERED or READ indicates delivery. Report read or reply events only if returned. Do not reveal reply contents. Keep PENDING_RECEIPT and UNKNOWN distinct. A draft awaiting confirmation or expired before submission has no channel delivery outcome. Never resend or switch channels.
