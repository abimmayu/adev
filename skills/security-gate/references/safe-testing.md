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

## Cross-site scripting

Check each type. One safe page says nothing about the others.

| Type | Where it hides | Harmless test |
|---|---|---|
| Stored | Names, comments, addresses and file names, shown later to others, above all to admins | Save `<b>test-123</b>`, then open every page, email and export that shows it |
| Reflected | Search words, error messages and form values taken from the URL | Put the marker in the address |
| In the browser | Scripts that write `location`, messages or stored values into the page | Search for `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `dangerouslySetInnerHTML`, `v-html`, `{@html}` and `bypassSecurityTrust` |
| Attributes | Values inside a tag | Try `" data-test="123` and look for a new attribute |
| Links | Profile, website and redirect addresses | Save `javascript:void(0)` as a link. It must be refused |
| Rich content | Markdown, editors, SVG uploads and AI answers | Send the marker through each one |

It passes when the marker appears as plain text and the page source shows it escaped. Bold text, a new attribute or a working `javascript:` link is a hole.

Fix it where the text is shown, with the escaping of the framework. Use a maintained sanitizer when HTML is really needed. Add a content security policy as a second line of defence.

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
