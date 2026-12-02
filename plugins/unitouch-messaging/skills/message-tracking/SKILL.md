---
name: message-tracking
description: Find UniTouch CPaaS SMS and email sending records or check the status and delivery receipt of a specific message, including one just sent.
---

# Message tracking

- For a specific message, use `cpass_delivery_get`. When the user says “the one I just sent,” reuse the message ID and app, or the operation ID, from the current conversation. Supply exactly one lookup reference: `operationId`, `draftId`, or `appRef` with `messageId`. If no reference is available, ask for it or offer to find the record in the selected app's history.
- Report the platform's acceptance and the delivery state separately. `PROVIDER_SUBMITTED` means the provider accepted the submission. Report delivery only for `DELIVERED`. If the outcome is uncertain, continue using the original reference.
- To list or search records, use `cpass_message_history_list` for one authorized app. Resolve its `appRef` with `cpass_capabilities_get` if necessary. Set `channel` to `SMS` or `EMAIL` for a single channel. Defaults are the past seven days, page 1 and 10 records. Use ISO 8601 timestamps with a timezone for custom ranges of up to 90 days. Apply recipient or delivery-status filters when requested. Recipients in the results are masked.

Single-message status requires `cpass.read`. History also requires `cpass.history.read`. If authorization is needed, have the user approve the requested lookup scope in their host and keep the original app, references, and filters.
