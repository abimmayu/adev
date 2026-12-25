# Safe testing

The goal is to prove a hole exists with the least effect possible, then close it.

## Before you start

- Test only an app the user owns or has written permission to test. If you are unsure, ask.
- Use a local copy or a staging environment that shares nothing with production: no database, storage, queue, keys, email, SMS or payment account.
- Check where the app points before the first request. Read its environment and connection settings. "Local" apps often use the production database.
- Use invented accounts and data. Create at least two users, and two tenants if the app has them.
- Know how to reset the environment.

## Allowed on a test copy

- Changing IDs, roles, prices and hidden fields in requests
- Harmless markers instead of working attacks, such as `<b>test-123</b>`
- A handful of parallel requests to test double payment or stock
- A few tries over a rate limit, to see that it starts
- Expired, altered or missing tokens

## Production

Without permission for the exact action, only read the code and config. With permission, make single, ordinary, read-only requests, such as reading the response headers of a public page.

## Never

- Load or denial-of-service tests, password guessing, or automated attack scans on a live system
- Deleting, changing or encrypting real data
- Opening, copying or showing real personal data. If you reach any, stop, note where, and do not save it
- Real payments, messages or emails
- Leaving test accounts, files, back doors or switched-off protections behind
- Testing other people's services, including the payment, AI or hosting provider
- Using a secret you found to see whether it works. Report it and have it replaced

## Record

For each finding, write what you sent, what came back, why it matters, and how to repeat it. Mask secrets and personal data.

Stop and tell the user at once if you find a leaked live key, signs that someone already got in, or real data open to the public.

## Afterwards

Remove test data and accounts, turn every protection back on, run the full test suite, and walk through the normal user flow.
