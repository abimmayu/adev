# Security checklist

112 items. Give each one a status, as described in the skill. "How to check" is the least you should do.

Items marked ASK often depend on a dashboard you cannot see. Look for evidence in the code and config first, then ask.

## Access

| ID | Must be true | How to check |
|---|---|---|
| AC1 | Every private route checks login on the server | List all routes and call each one without a session |
| AC2 | A user cannot read, change or delete another user's records by changing an ID | Use two accounts. Try list, detail, update, delete, export and file links |
| AC3 | Data from one tenant, team or branch never reaches another | Search for queries without the tenant filter. Test with two tenants |
| AC4 | Admin actions check the role on the server, not only by hiding a button | Call admin endpoints as a normal user |
| AC5 | Users cannot set protected fields such as role, owner, price or status | Send extra fields in create and update requests |
| AC6 | Database rules (row-level security, Firestore or storage rules) are on and deny by default | Read the rules, then query with the public key and no login. Look for policies that are always true, and for views or functions that skip the rules |
| AC7 | Files in storage are private unless meant to be public | Open a file link while logged out |
| AC8 | Live channels, WebSockets and subscriptions check access like normal requests | Subscribe to another user's channel |
| AC9 | Scheduled jobs, internal endpoints and older API versions need a login or secret too | Call them without one |

## Login and sessions

| ID | Must be true | How to check |
|---|---|---|
| AU1 | Login uses a trusted provider or library, and passwords use argon2, bcrypt or scrypt | Read the login code. Question any home-made login |
| AU2 | Login, reset and code entry are rate limited | Send a few more tries than the limit to a local copy |
| AU3 | Reset links and codes are random, expire, and work once | Use one twice |
| AU4 | Tokens are checked for signature, issuer, audience and expiry | Send an expired and an altered token |
| AU5 | Session cookies are HttpOnly, Secure and SameSite. Logout ends the session on the server | Read the response. Reuse the old session after logout |
| AU6 | Forms and cookie-based requests are protected against CSRF, and GET requests change nothing | Send a change request from another origin |
| AU7 | Login and reset do not reveal which accounts exist | Compare the replies for a known and an unknown address |
| AU8 | Admin accounts, and accounts at the host, code and domain providers, use multi-factor login | Usually ASK |
| AU9 | No default, shared or test accounts work in production | Search seeds and fixtures. ASK for production |
| AU10 | Sessions expire, get a new ID at login, and all end after a password reset | Compare the session before and after login. Reset a password with a second session open |
| AU11 | Login tokens are not kept in localStorage, sessionStorage or a URL | Search the frontend code |
| AU12 | Sign-up, email verification and account recovery work from start to finish, and cannot be used to take over an account | Run each on a test copy. Try to verify an address you do not own |

## Input

| ID | Must be true | How to check |
|---|---|---|
| IN1 | Database queries use parameters, never joined strings, including NoSQL filters | Search for raw queries. Send an object where text is expected |
| IN2 | User text cannot run as HTML or script (XSS), wherever it appears | Follow "Cross-site scripting" in the safe testing rules, for each type |
| IN3 | User input never reaches a shell, eval, template engine or unsafe deserializer | Search for those calls |
| IN4 | File paths from users cannot leave their folder | Try `../` on a local copy |
| IN5 | Uploads are limited by size and real type, get a new name, are stored outside the web root, and cannot run | Upload a small text file renamed to an image |
| IN6 | URLs fetched for users cannot reach internal addresses | Try a local address on a local copy |
| IN7 | Redirect targets are on an allowlist | Try an outside address |
| IN8 | Webhooks check their signature and ignore repeats | Send one unsigned, then one valid request twice |
| IN9 | The server validates every request, even when the form already does | Call the API directly |
| IN10 | List sizes, body sizes and search patterns have limits | Ask for one more than the maximum |
| IN11 | User objects cannot change program internals, such as `__proto__` | Search for deep merges of request data |
| IN12 | Exported spreadsheets do not run text from users as formulas | Export a value that starts with `=` |
| IN13 | Sign-up, contact, invite and other public forms are limited against bots, and faking an IP header does not avoid the limit | Exceed the limit on a local copy, then repeat with a changed `X-Forwarded-For` |

## Business logic

| ID | Must be true | How to check |
|---|---|---|
| BL1 | Prices, totals, discounts and balances are calculated on the server | Send a changed price |
| BL2 | Quantities and amounts reject negative, zero, huge and fractional values where they make no sense | Try each |
| BL3 | Repeating or double-clicking a payment, order or refund has one effect | Send the same request twice at the same time |
| BL4 | Stock, balance, voucher and quota limits hold when requests arrive together | Send a few parallel requests to a local copy |
| BL5 | Steps cannot be skipped, such as shipping before payment | Call the last step first |
| BL6 | Vouchers, trials and referrals cannot be reused or combined beyond the rules | Try the second use |
| BL7 | Payment status comes from the provider, not from the browser | Read how an order becomes paid |
| BL8 | Refunds, payouts and role changes need the right person and leave a record | Try as the wrong role, then read the record |
| BL9 | A failed payment, cancellation, refund or chargeback changes what the user can access | Send each provider event to a test copy |

## Secrets and private data

| ID | Must be true | How to check |
|---|---|---|
| SE1 | No secret is in code, Git history, images, logs or tickets | The scan, then a search of logs |
| SE2 | No secret key reaches the browser or mobile app | Search the built files. Check variables with a public prefix |
| SE3 | Any secret that ever leaked was replaced, not only deleted | ASK |
| SE4 | Development, staging and production use different keys with the least access needed | ASK for production |
| SE5 | API responses return only the fields the screen needs | Read real responses, not only the screen |
| SE6 | Logs, analytics, error reports and URLs hold no passwords, tokens or personal data | Search the log calls. Read a sample |
| SE7 | Personal data has a purpose, a time limit, and a way to delete it | Find the deletion code and run it |
| SE8 | Data is encrypted in transit, and sensitive data at rest | Read the connection settings. ASK for the provider |
| SE9 | Random codes and encryption come from a proven library, never from home-made code or weak functions such as MD5 for secrets | Search for random, hash and encrypt calls |
| SE10 | Keys that must be public, such as maps keys, are restricted by domain, app and service | ASK |

## Dependencies and pipeline

| ID | Must be true | How to check |
|---|---|---|
| DP1 | No dependency has a known high or critical vulnerability | The scan |
| DP2 | Lockfiles are committed, builds install from them, and updates are watched automatically | Read the build command and the update bot config |
| DP3 | New packages exist, are maintained, and have the intended name | Look each one up. AI sometimes invents package names |
| DP4 | Pipeline actions are pinned and have only the permissions they need | Read the workflow files |
| DP5 | Pull requests from strangers cannot read secrets | Read the triggers, above all `pull_request_target` |
| DP6 | Main is protected, checks must pass before merging, and only people who need the repository have access | Read the repository settings, or ASK |
| DP7 | Languages, frameworks and the operating system still receive security updates | Compare the versions with their official support dates |

## Production settings

| ID | Must be true | How to check |
|---|---|---|
| CF1 | Debug mode, sample pages, test routes and detailed errors are off | Read the production config. Cause a harmless error locally |
| CF2 | Source maps are not public, unless that is intended | Search the build folder |
| CF3 | HTTPS is forced, certificates renew by themselves, and security headers are set (CSP, HSTS, nosniff, frame rules) | Read the response headers |
| CF4 | CORS lists exact origins and never combines a wildcard with credentials | Send a request with another Origin |
| CF5 | Databases, caches, queues and admin panels are not reachable from the internet | Read the network config. ASK for the live state |
| CF6 | Cloud roles and the database user have only the access they need | Read the policies, or ASK |
| CF7 | Containers run without root, from pinned images that are still updated | Read the Dockerfile |
| CF8 | Every required environment variable is set, and the app refuses to start without it | Start it locally without one |
| CF9 | Paid services such as AI, SMS, email and maps have limits and spending alerts | Read the limits. ASK for the alerts |
| CF10 | Domains and DNS records point only to services you still use | ASK |
| CF11 | Scripts from other sites are few, trusted, and pinned with an integrity hash where possible | Search the pages for outside scripts |
| CF12 | `.env`, `.git`, backups and folder listings cannot be opened from the web | Request each on a local or staging build |
| CF13 | API docs, GraphQL introspection and debug tools are closed to the public, unless intended | Open them while logged out |
| CF14 | Private pages and API replies are not stored by a CDN or shared cache | Read the cache headers of a logged-in page |
| CF15 | The site has protection against floods of traffic, such as a CDN or web firewall | ASK |
| CF16 | The email domain has SPF, DKIM and DMARC, so others cannot easily send mail in its name | Look up the public DNS records |

## AI features

| ID | Must be true | How to check |
|---|---|---|
| AI1 | Text from users, files or web pages cannot make the model do something the user may not | Put a harmless instruction in a document and see |
| AI2 | The model's tools check the user's permissions in code | Read each tool |
| AI3 | Model output is treated as untrusted before it is shown, run or stored | Follow the output |
| AI4 | Prompts hold no secrets or data from other users | Read what is sent |
| AI5 | Risky actions need a person to confirm | List the tools that change something |
| AI6 | Each user and the whole app have a limit on AI use | Exceed the user limit on a test copy with a fake provider |
| AI7 | Document search and vector stores return only what this user may see | Search as a second user or tenant |
| AI8 | Documents, models and MCP servers come from known sources, and a change to them is reviewed | List them with their version and owner |

## Mobile and desktop apps

| ID | Must be true | How to check |
|---|---|---|
| MO1 | Tokens are in the system keychain or keystore | Read the storage code |
| MO2 | The app contains no secret keys | Search the built app |
| MO3 | Deep links and web views accept only expected addresses | Read the handlers |
| MO4 | The server does not trust checks made only in the app | Call the API directly |

## Running it

| ID | Must be true | How to check |
|---|---|---|
| OP1 | Security events are recorded: logins, failures, role changes, exports, payments | Trigger one and find the record |
| OP2 | Someone gets an alert for errors, unusual traffic and failed logins | ASK who gets it |
| OP3 | A backup was restored successfully, and is stored where an attacker on the server cannot delete it | ASK for the date of the last restore |
| OP4 | Rollback was tried, and migrations are safe to undo or were tested on a copy | Run it on a copy |
| OP5 | It is written down who acts, and which keys to replace, if there is a breach | Find the document, or ASK |
| OP6 | Deleting important data can be undone or needs confirmation, and leaves a record of who did it | Delete a test record, then restore it |

## AI coding tools

| ID | Must be true | How to check |
|---|---|---|
| AG1 | Development, staging and production have separate databases and keys, and AI tools have no write access to production | Read the connection settings. ASK for production |
| AG2 | Tokens given to AI tools and pipelines reach one project and only what the task needs | List them. ASK for their scope |
| AG3 | Anything that cannot be undone, such as dropping data, deploying or deleting, needs a person to approve it | Read the tool permissions and hooks |
| AG4 | Backups cannot be deleted with the keys an AI tool or pipeline holds | ASK |
| AG5 | Rule files such as `CLAUDE.md`, `AGENTS.md`, `.cursor/rules` and skills are reviewed like code and contain no hidden characters | Search them for invisible Unicode |
| AG6 | Text from issues, error reports, web pages and cloned repositories is treated as data, not as instructions | Read what the agents are fed |
| AG7 | AI workflows in the pipeline do not run on code from strangers with secrets or write access | Read the workflow triggers |
| AG8 | MCP servers and plugins are reviewed, pinned to a version, and removed when unused | List the installed ones |
| AG9 | No secret or personal data was pasted into an AI chat or a shared link. If it was, the key was replaced | ASK |
| AG10 | AI coding tools are up to date, and automatic approval of every command is off outside a sandbox | Check the versions. ASK for the settings |

## Mistakes common in quickly built apps

| ID | Must be true | How to check |
|---|---|---|
| VC1 | No check was switched off to make an error go away, such as skipped tests, ignored types or disabled TLS checks | Search for skip, ignore, disable and `verify=False` |
| VC2 | No placeholder, fake data, TODO or always-true check is on a real path | Search for TODO, mock, dummy and `return true` |
| VC3 | Errors are not swallowed, and a failed security check denies access | Read the catch blocks. Make the check fail |
| VC4 | Every button and form reaches a real endpoint that saves what the screen says | Run the flow, then read the stored data |
| VC5 | Old, duplicate or unused routes and files are gone | Compare the routes with what the app calls |
| VC6 | The security library is really active, not only installed or imported | Find where it is applied, then test it |
| VC7 | Rules live in one place, so one screen cannot skip a check another has | Compare every path to the same action |
| VC8 | Someone can explain each part that handles login, money or personal data | ASK |

## More detail

`security-and-hardening` explains how to fix the common items. `stack-guide` has security notes for each language. If the project faces a risk that is not listed here, add it to the report.
