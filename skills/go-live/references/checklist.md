# Go-live checklist

45 items. Security is not repeated here, because `security-gate` covers it.

| Level | Use it for | Items that count |
|---|---|---|
| `page` | A site without login or stored user data | `page` |
| `app` | Anything with accounts, or that stores user data | `page` and `app` |
| `critical` | Money, health, children, sensitive data, or a business that stops when it is down | All |

If two levels fit, use the higher one.

## Pages

| ID | Level | Must be true | How to check |
|---|---|---|---|
| WB1 | page | The main flows work in current Chrome, Safari and Firefox, and on a real phone | Walk through them. ASK for devices you do not have |
| WB2 | page | Missing pages and server errors show a helpful page with the right status code | Open a wrong address. Cause a harmless error on a test copy |
| WB3 | page | No broken links, placeholder text, test data or console errors remain | Crawl the site locally and read the console |
| WB4 | page | Shared links show the right title, description and image | Read the page head. N/A for a private tool |
| WB5 | page | Search engines can index production if that is wanted, and never staging | Read robots rules, sitemap, canonical links and headers on both |
| WB6 | page | The main flows work with a keyboard and a screen reader | Follow `accessibility-engineering` |
| WB7 | page | The main pages are fast enough on a phone | Three Lighthouse runs for each, see `shipping-and-launch` |

## Domain and email

| ID | Level | Must be true | How to check |
|---|---|---|---|
| DO1 | page | HTTPS works on every address, and all variants redirect to one | Request the http, https, www and bare addresses |
| DO2 | page | The domain and certificate renew by themselves, and their end dates are known | Read the certificate and public domain record. ASK about renewal |
| DO3 | page | DNS changes are planned, and the old values are written down | Find the note, or ASK |
| DO4 | app | Emails for sign-up, reset and receipts arrive, and not in spam | ASK the user to receive one |

## Strength

| ID | Level | Must be true | How to check |
|---|---|---|---|
| RL1 | app | The main flows hold at twice the expected peak | Run a load test on staging only, with permission. Record users, response times and errors |
| RL2 | app | The app keeps working when an outside service is slow or down | Block each one on a test copy. Look for timeouts and limited retries |
| RL3 | critical | A timeout or retry never charges, ships or sends twice | Cut the reply after the provider has accepted, then retry on a test copy |
| RL4 | app | The database has enough connections, the indexes it needs, and room to grow | Read the pool and plan limits, and the slow queries |
| RL5 | app | A deploy or restart does not cut off running requests or jobs | Restart a test copy during a request |
| RL6 | app | Scheduled jobs run once, in the right time zone, and report failure | Read the schedule and the last runs |
| RL7 | page | A health check tells the host when the app is broken | Call it, then break a dependency on a test copy |

## Recovery

| ID | Level | Must be true | How to check |
|---|---|---|---|
| RC1 | app | It is written down how long the app may be down and how much data may be lost | ASK the owner |
| RC2 | app | The backup schedule meets that target, and a timed restore proved it | ASK for the date and duration of the last restore |
| RC3 | page | Rollback was tried, and the time it takes is known | Do it on staging |
| RC4 | critical | There is a plan for losing the server, the region or the provider | Find the document, or ASK |

## Watching

| ID | Level | Must be true | How to check |
|---|---|---|---|
| WA1 | page | A service outside the host checks that the site is up | ASK which one |
| WA2 | page | A test alert reached a real person | ASK them to confirm |
| WA3 | app | Errors are collected with the version that caused them | Trigger one on staging and find it |
| WA4 | app | Someone can see traffic, errors, response times and key business numbers | Open the dashboard, or ASK |
| WA5 | app | Spending limits or alerts exist for hosting and paid services | ASK |

## Legal and privacy

| ID | Level | Must be true | How to check |
|---|---|---|---|
| LE1 | page | The privacy notice matches the data the site really collects | List forms, cookies, analytics and outside services, then compare |
| LE2 | page | Tracking waits for consent where the law requires it | Load the page and see what starts before consent. ASK which countries apply |
| LE3 | app | Terms, prices, cancellation and refunds are easy to find | Look for them before payment |
| LE4 | app | Users can ask for their data or have their account deleted | Follow the route |
| LE5 | page | Libraries, fonts, images and text may be used for this purpose | List the licenses and look for restrictions |
| LE6 | critical | Someone qualified checked the rules for payments, health, children or other regulated data | ASK |

## People

| ID | Level | Must be true | How to check |
|---|---|---|---|
| PE1 | page | The release is at a quiet time, with people available afterwards | ASK for the time |
| PE2 | page | One named person decides on launch and rollback, and can be reached | ASK for the name |
| PE3 | page | The business owns the hosting, domain, repository and payment accounts, and two people can get in | ASK |
| PE4 | app | Someone watches the first hour and the first day | ASK for the name |
| PE5 | app | Users can report a problem, and someone answers | Follow the contact route |
| PE6 | app | There is a way to tell users about an outage that works when the app is down | ASK |
| PE7 | app | Steps for the most likely failures are written down | Find the document |

## Rollout

| ID | Level | Must be true | How to check |
|---|---|---|---|
| RO1 | page | The checks after release are listed, starting with the main user flow | Write them now |
| RO2 | app | Staging runs the same version and settings as production, apart from keys and data | Compare them |
| RO3 | app | Migrations ran on a copy of realistic size, and the time was measured | Run them there |
| RO4 | app | It is clear how success is measured, and the numbers arrive | Trigger an event on staging |
| RO5 | critical | New features open to a few users first and can be switched off | Read the flag or rollout settings |
