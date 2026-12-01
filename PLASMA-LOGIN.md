# Optional KDE Plasma Login Manager authentication

**Experimental.** Native KDE screen unlocking already worked without editing PAM on the tested Arch Linux laptop. This guide is only for `plasmalogin`, not SDDM. Password remains the primary method. This matcher is not security-certified; do not enable it for production or privileged authentication. Do not change `system-auth`, `system-login`, `sudo`, SSH or polkit.

The following was tested on one ASUS VivoBook S435EA running Arch Linux. PAM stacks vary by installation and can change on updates. Review the vendor stack and all included auth rules before changing anything. Do not use this workaround if they differ from the tested structure, if you use alternative authentication modules, or if you cannot recover locally. Keep a logged-in password-authenticated TTY and a root recovery shell available before logging out.

Check the display manager and configuration:

```sh
systemctl status display-manager --no-pager
grep -HnEv '^[[:space:]]*(#|$)' /etc/pam.d/{system-auth,system-login,system-local-login} /usr/lib/pam.d/plasmalogin
```

The tested `system-login` auth section uses `pam_shells`, `pam_nologin`, then includes `system-auth`. The tested `system-auth` auth section uses `pam_faillock preauth`, optional systemd-homed authentication, `pam_unix`, `pam_faillock authfail`, `pam_permit`, `pam_env`, and `pam_faillock authsucc` in that order. The vendor `plasmalogin` stack includes `system-login` followed by optional keyring and KWallet auth modules. Keep all existing account, password and session sections unchanged.

If `/etc/pam.d/plasmalogin` already exists, do not overwrite it; review and back it up separately. Otherwise:

```sh
sudo install -m644 /usr/lib/pam.d/plasmalogin /etc/pam.d/plasmalogin
sudoedit /etc/pam.d/plasmalogin
```

Replace only the `auth include system-login` line with the tested local auth block:

```text
auth       required                    pam_shells.so
auth       requisite                   pam_nologin.so
auth       requisite                   pam_faillock.so preauth
-auth      [success=3 default=ignore]  pam_systemd_home.so
auth       [success=2 default=ignore]  pam_unix.so try_first_pass
auth       [success=1 default=bad]     pam_fprintd.so max-tries=1 timeout=5
auth       [default=die]               pam_faillock.so authfail
auth       optional                    pam_permit.so
auth       required                    pam_env.so
auth       required                    pam_faillock.so authsucc
```

Do not remove the remaining vendor auth lines for keyrings. Do not change account or session checks. The local override intentionally omits `nullok`. Recheck the vendor and included PAM rules after system updates; the local copy takes precedence over vendor updates.

Test password login first. At a fresh login prompt, submit the empty password field to begin fingerprint verification, then touch the enrolled finger. If a fingerprint fails, wait until the current attempt has ended before submitting the password. The five-second timeout and one attempt reduce the delay; a password submitted while fingerprint authentication is still running may be ignored. This is a sequential PAM workaround, not a simultaneous password and fingerprint UI. Failed combined attempts may count toward the configured faillock limit. KWallet cannot unlock automatically after a fingerprint-only login because it has not received the password.

Rollback from the recovery TTY: if the local override was created by this guide and there was no previous local configuration, run:

```sh
sudo rm /etc/pam.d/plasmalogin
```

Otherwise restore the previous local configuration from your own backup. No restart of the display manager is necessary for new PAM transactions. Restore the password stack before removing the experimental driver. If you have any doubt about the security or correctness of your PAM stack, use password-only login and the native KDE screen locker instead.

Upstream feature request: https://bugs.kde.org/show_bug.cgi?id=506025
