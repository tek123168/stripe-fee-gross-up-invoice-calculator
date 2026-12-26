# Stripe Fee Gross-Up & ACH Cap Formula Reference

Adding 2.9% + $0.30 directly to an invoice still leaves you short because Stripe charges 2.9% on the added fee itself. This lightweight MIT-licensed repo gives you the exact reverse gross-up math in Python and JavaScript for domestic cards, international cards, and $5-capped US ACH Direct Debit.

Run the live interactive calculator (or embed it on your site):
**[EasyPayRequest.com Stripe Fee Calculator](https://easypayrequest.com/stripe-fee-calculator?utm_source=github&utm_medium=readme&utm_campaign=stripe_fee_repo)**

## Reverse Gross-Up Formula
- **US Domestic Card (`2.9% + $0.30`):** `gross = (target_net + 0.30) / (1 - 0.029)`
- **US ACH Direct Debit (`0.8%`, capped at `$5.00`):**
  - If `target_net / (1 - 0.008) >= 625.00`: `gross = target_net + 5.00`
  - Else: `gross = target_net / (1 - 0.008)`

## Run Examples
```bash
python3 stripe_fee_math.py 1500
node stripe_fee_math.js 1500
```
