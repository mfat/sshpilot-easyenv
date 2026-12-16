<!-- Source: https://easyenv.io/docs/cli/auth -->
<!-- Saved: 2026-12-17 -->

# Authentication

The CLI authenticates with a service token, generated on your profile in the dashboard. A token does not expire; delete it to revoke it.

## Mint a service token
In the dashboard, open the profile menu (your name at the bottom of the sidebar) and click **Command line**, then **Generate token** under *Sign in*. The same token is on your profile page, on the **Service Token** card. The token belongs to you, not to one account: it can do what you can do in every account you belong to, and it works until you delete it. See [API authentication](https://easyenv.io/docs/api/authentication) for rotating and revoking it.

## Log in
```sh
$ easyenv auth login --token <your-token>
Logged in as [[email protected]](https://easyenv.io/cdn-cgi/l/email-protection) (k2v9...) on https://api.easyenv.io
Active account: m1eXw2WG

$ easyenv status
Server:  https://api.easyenv.io
Auth:    OK ([[email protected]](https://easyenv.io/cdn-cgi/l/email-protection))
Account: m1eXw2WG
Machines: reached through the connection broker, no VPN
          `easyenv diagnose <m>` checks the path to one
```

The CLI checks the token against the API before saving it, writes it to `~/.config/easyenv/config.yaml` (mode 0600) and makes your personal account the active one. Leave out `--token` to be prompted for it with hidden input. The CLI never asks for an email or password.

## Select an account
Many users belong to multiple accounts. Pick the active one:
```sh
easyenv account list
easyenv account use <account-uuid>
easyenv account current
```

The account id is on the account's [General](https://easyenv.io/docs/account/overview) page, and the Command line page builds the `account use` line for you.

## Env vars for CI
For CI pipelines, skip `auth login` entirely and pass credentials via env vars. The CLI reads them on every invocation:

| Field | Type | What it does |
| --- | --- | --- |
| EASYENV_SERVER |  | Server URL. Defaults to https://api.easyenv.io. |
| EASYENV_TOKENRequired |  | Service token. |
| EASYENV_ACCOUNT |  | Account UUID. Overrides the active account; without it, requests go to the one in the config file. |
| EASYENV_NO_UPDATE_CHECK |  | Set to 1 to skip the daily check for a newer release. CI runs skip it already. |

## Log out
```sh
easyenv auth logout       # clear the token from the config file
easyenv auth whoami       # show who the active token belongs to
```
