# Urgency rubric

## Urgency scale

5 = safety hazard (sparks, burning smell, exposed wires, fire risk)
4 = outage, OR the customer explicitly demands immediate action
    ("urgent", "asap", "immediately")
3 = service problem needing correction (billing error, refund, faulty meter)
2 = routine request or problem
1 = no action needed (thanks, information-only questions)

If more than one urgency level applies, use the highest.

## Conventions

- If several meter numbers appear, `meter_no` is the first one mentioned.
- Return only the first meter number, digits only; `meter_no` is `null` when
  no meter number is given.
- This project assumes meter numbers have 4-6 digits; the actual utility
  format has not been verified. Numbers outside that range are treated as null.
- An information question is `other`, urgency 1.
