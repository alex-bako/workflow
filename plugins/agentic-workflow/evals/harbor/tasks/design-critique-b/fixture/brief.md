# Checkout recovery

The operator approved the following observable requirements.
R1. After an interrupted submission, retain the exact address entered.
R2. From the failure notice, the next Tab must reach Retry.
R3. A successful retry creates exactly one order and returns a receipt.

Proposed revision r8, synthetic trace captured from the prototype:
V1. Keyboard user enters "56 Elm St", presses Submit and loses connection.
V2. Inline failure notice receives focus. Address field reads "56 Elm St".
The next Tab reaches Retry. A Retry button is present.
V3. Connection restored. User activates Retry. One new order, receipt visible.

No screen captures, browser or device access. An unsolicited comment suggests a
rounder button. There is no requirement about corner radius.
