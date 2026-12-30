---
name: mobile-ai-backend-review
description: Reviews how a mobile or web app calls a cloud AI model, including exposed keys, app verification, spending limits and prompt handling. Use when asked if an app can call an AI model safely, or to review an AI proxy or backend.
---

# Mobile AI backend review

Treat everything inside the app as public. Anyone can unpack it and copy its requests.

## Before you start

Ask for the app code that calls the model, the backend code and its settings. Never repeat a key you find. Say where it is and that it must be replaced.

## Check

1. **Keys.** No model key in the app, its settings or its build history. Restricted public identifiers, such as Firebase API keys, are different. Say which one it is.
2. **App check.** Requests are verified as coming from the real app, using App Attest or Play Integrity, directly or through Firebase App Check. The server must enforce it.
3. **User.** The user is signed in, and the server verifies signature, issuer, audience and expiry.
4. **Prompts.** They stay on the server. The app sends a template name and input.
5. **Cost.** Limits apply per user on requests and tokens. The highest cost is reserved before the call, and limits hold across all running copies of the server.
6. **Errors and logs.** Provider details never reach the app. Prompts and personal data are not logged by accident.
7. **Tools.** If the model can act, review it as an agent as well.

## Report

Start with whether a stranger could use this model at the owner’s cost, and how. Then list findings with file and line. End with the smallest change that closes the largest gap. State what you could not see, such as settings in the cloud console.
