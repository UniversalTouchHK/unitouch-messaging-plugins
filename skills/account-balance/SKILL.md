---
name: account-balance
description: Check the connected UniTouch CPaaS company's account balance, total available funds, and settlement currency.
---

# Account balance

Call `cpass_balance_get` with no arguments. The tool reads the company bound to the current connection. If the user asks about a different company, have them switch the connection to that company.

Report the account balance and the total available amount with the returned currency. The total available amount can include credit. If the host asks for authorization, have the user grant `cpass.balance.read`.
