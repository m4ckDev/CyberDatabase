# Credential Hygiene: Auditing Your Own Machines

Attackers go after stored credentials first because it works: browser password
stores, OS credential vaults, and SSH keys are high-value, low-noise targets.
This guide is about checking **your own** machines and shrinking that surface —
without extracting or printing anyone's secrets.

## The audit questions

For each machine you own, be able to answer:

1. Are browser passwords protected by a real master password / OS account lock,
   or readable by any process running as you?
2. Are there SSH private keys on disk **without a passphrase**?
3. Are credentials sitting in plaintext files — scripts, notes, `.env` files,
   shell history?
4. Is a password manager in use, or is the browser the password manager?
5. Are old, forgotten accounts still saved for services you no longer use?

## Checks you can run on your own machine

### SSH keys (names and permissions only — never print key material)

```bash
ls -la ~/.ssh
ssh-keygen -y -P "" -f ~/.ssh/id_ed25519 >/dev/null 2>&1 && echo "WARNING: key has no passphrase"
```

- Private keys should be mode `600`; the `.ssh` directory `700`.
- Every private key should have a passphrase, with `ssh-agent` so you only
  type it once per session.
- Remove keys you no longer recognize — if you cannot name the system a key
  unlocks, retire it there too.

### Plaintext secrets in files

```bash
# Look for filenames that commonly hold secrets (review hits yourself)
find ~ -maxdepth 3 \( -name "*.env" -o -name "*password*" -o -name "*credential*" \) 2>/dev/null
```

Review each hit: move real secrets into a password manager or a secrets file
with strict permissions, and rotate anything that was sitting in plaintext.

### Browser password stores

- Prefer a dedicated password manager (Bitwarden, 1Password, KeePassXC) with a
  strong master password, and **turn off** the browser's built-in password
  saving once you have migrated.
- If you keep browser saving: lock your OS account, enable full-disk
  encryption, and understand that anything running as your user can prompt or
  scrape around it.
- Export-and-delete old logins for services you no longer use.

### OS credential vaults

- Windows Credential Manager / macOS Keychain / GNOME Keyring accumulate
  entries silently. Review them quarterly and delete stale entries.
- Pay attention to entries you do not recognize — an unknown saved credential
  is worth investigating, not just deleting.

## Habits that remove the target

- **Unique password per service**, generated, stored in the manager. Reuse is
  what turns one site's breach into your email account.
- **Passkeys / FIDO2** wherever offered — there is no reusable secret to steal.
- **MFA on email first.** Your inbox resets everything else.
- **Lock the screen.** Most "credential theft" needs a running, unlocked
  session. Short auto-lock times are a real control.
- **Full-disk encryption** (BitLocker, FileVault, LUKS) so a lost machine is
  not a credential harvest.
