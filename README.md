# PhishGuard

A command-line tool that checks a URL for common signs of phishing and gives it a risk level.

## What it checks

- Whether an `http://` address is used instead of HTTPS
- Unusually long URLs (over 75 characters)
- Suspicious words such as `login`, `verify` or `password`
- An IP address used instead of a domain name
- Multiple subdomains

Each finding adds to a score, which is shown as **LOW**, **MEDIUM** or **HIGH** risk. Scans are saved to `scan_history.json` in the folder you run it from.

## Run it

Needs Python 3 and no extra packages.

```bash
git clone https://github.com/plkchouhan-codes/PhishGuard.git
cd PhishGuard
python phishguard.py
```

## Example

Scanning `http://192.168.1.1/login-verify` gives (shortened):

```text
Risk Score: 7
Risk Level: HIGH
Findings: HTTPS is not used, Suspicious keyword found: login,
          Suspicious keyword found: verify,
          IP address used instead of domain name
```

## Tests

```bash
python -m unittest
```

## Limitations

This is a rule-based estimate. A LOW result does not guarantee that a website is safe.

- Keywords are matched as whole words, so joined words such as `securelogin` are missed
- An address typed without `http://` or `https://` is treated as HTTPS
