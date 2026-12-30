# Persistence Audit: Finding Autostart Entries on Your Own Machines

Persistence is how software survives a reboot — legitimate updaters use it,
and so does malware. The defensive skill is knowing **every** autostart entry
on your machines and being able to explain each one.

The toolkit ships a read-only inventory tool for this:

```bash
python -m src.persistence_audit
python -m src.persistence_audit --output autostart.json --format json
```

It **lists** entries only. It does not remove, disable, or modify anything —
decisions come after review.

## Where autostart hides, by OS

### Windows

- Registry: `HKCU\...\Run`, `HKLM\...\Run`, and the `RunOnce` variants
- Startup folders (per-user and all-users)
- Scheduled Tasks that trigger at logon or boot
- Services set to automatic start

Review with Autoruns (Sysinternals) for the full picture — it is the reference
tool for this job.

### Linux

- User and system crontabs (`@reboot` lines especially)
- `~/.config/autostart/*.desktop`
- systemd services with `WantedBy=multi-user.target` and user units in
  `~/.config/systemd/user/`
- `/etc/rc.local`, shell profile files (`.bashrc`, `.profile`) for interactive persistence

### macOS

- `~/Library/LaunchAgents` and `/Library/LaunchAgents` / `/Library/LaunchDaemons`
- Login Items (System Settings → General → Login Items)
- Periodic/cron entries

## Review process

1. **Export the list** on a known-good day and keep it as your baseline.
2. For each entry ask: *What is this? Did I install it? Does it still need to run?*
3. Entries that fail review, in rough order of concern:
   - Programs running from temp folders, Downloads, or random-named directories
   - Entries with misspelled versions of well-known names ("WindowsUpdateHelper"
     that is not from Microsoft, "svch0st", and friends)
   - Unsigned binaries in autostart on Windows (Autoruns shows signatures)
   - Scripts invoking interpreters (`python`, `powershell`, `bash`) with hidden
     windows or encoded/obfuscated arguments
   - Entries pointing at files that no longer exist (leftover, low risk, clean up)
4. **Diff against baseline** monthly. New persistence is a change to explain —
   either you installed something, or something installed itself.
5. If you find a genuinely suspicious entry on a machine you care about:
   preserve the file and its timestamps, disconnect the machine from the
   network, and investigate before deleting — deletion destroys evidence.

## Reducing the surface

- Uninstall software you no longer use; its updaters persist too.
- Prefer per-user installs; they cannot write machine-wide autostart.
- Keep an admin account separate from your daily account — most persistence
  writes need the privileges you are running with.
