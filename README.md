# tscsync-msr

AUR package for [D3MY-1/tscsync](https://github.com/D3MY-1/tscsync): a userspace fix
for the **firmware TSC warp** that makes Linux reject the TSC clocksource on some
AMD laptops. It aligns the per-core TSCs at boot and after resume, then makes
**tsc the default clocksource**, with hpet as a verified fallback.

> **Status: experimental.** Known good on: Lenovo Legion 5 / Ryzen 5 5600H (the
> board upstream's bug report came from and the one this package was written on).
> Needs Secure Boot off, because it writes MSR 0x10.

## Not the same as `aur/tscsync`

| | `aur/tscsync` (Zanasin) | `tscsync-msr` (this) |
|---|---|---|
| when it runs | UEFI pre-boot driver, before Linux | userspace, at `sysinit.target` and after resume |
| boot loader | GRUB, systemd-boot, rEFInd only | any (Limine, GRUB, systemd-boot, EFI stub…) |
| after S3 resume | cannot help, the firmware warps the TSC again | re-aligns and re-verifies |
| modifies the ESP | yes | never |

## The bug in one paragraph

Some firmware boots the BSP with a TSC that is seconds behind the other cores. The
kernel's boot-time cross-CPU sync check (`check_tsc_sync_source`) notices the offset,
refuses the TSC and keeps the slower HPET. Spoofing it with `tsc=reliable` alone is
dangerous: the offset is still there and time jumps. This package removes the
offset for real — from userspace, with MSR 0x10 — and only then switches.

## What it does

| When | What happens |
|---|---|
| early boot | `hpet` — accurate, nothing to synchronise yet |
| `sysinit.target` | `tscsync-msr.service`: align the TSCs, verify, switch to **tsc** |
| any sync/verification failure | falls back to `hpet`, the unit reports failure |
| after suspend/hibernate | `tscsync-msr-resume.service`: re-align, verify, switch back to tsc |
| want hpet | stop the units, or disable them (see below) |

`hpet` costs a syscall per `clock_gettime` (≈1.3 µs); `tsc` reads a register in the
vDSO (≈20 ns). That is the whole point — and why the package refuses tsc unless the
offsets were verified on *this* boot.

## Install

```
makepkg -si
reboot
```

`post_install` enables both units and, on Limine, adds the kernel argument for you:
if `/etc/default/limine` (or `/etc/limine-entry-tool.conf`, or a drop-in) already
defines `KERNEL_CMDLINE[default]`, it writes
`/etc/limine-entry-tool.d/50-tscsync-msr.conf` containing
`KERNEL_CMDLINE[default]+="tsc=reliable clocksource=hpet"`, and the shipped pacman
hook runs `limine-update` after the transaction (never mid-transaction, so no
half-built initramfs).

If the loader or the config is not recognisable, it prints the argument and the
per-loader command instead of guessing — a drop-in that *sets* the cmdline would
also suppress Limine's `/etc/kernel/cmdline` fallback and could strip `root=`.
`TSCSYNC_MSR_NO_LIMINE=1 sudo pacman -S …` skips all of it.

`tsc=reliable` is what makes the kernel offer tsc at all; `clocksource=hpet` keeps
early boot accurate, because userspace cannot align the MSRs before `sysinit.target`.

## Verify after the first reboot

If a step fails, stop and go back to hpet.

1. **TSC is registered and active**
   ```
   cat /sys/devices/system/clocksource/clocksource0/available_clocksource
   cat /sys/devices/system/clocksource/clocksource0/current_clocksource
   ```
   `tsc` in the first line, `tsc` in the second.
2. **Nothing jumped** — compare `date` with a phone before/after the reboot; look
   for `result: success` and no fallback in `journalctl -b -u tscsync-msr`.
3. **Offsets are really gone** (read-only):
   ```
   tsc-sync --measure
   ```
4. **Suspend/resume keeps it** — the case upstream cannot handle:
   ```
   sudo systemctl suspend        # resume, wait a few seconds
   tscsync-msr-check             # current: tsc, offsets aligned, units ok
   journalctl -b -u tscsync-msr-resume
   ```
5. **Is it worth anything on your machine?** Same game, same scene, hpet vs tsc
   (temporary hpet command below). CPU-bound titles gain a few percent to low
   double digits; GPU-bound ones gain nothing. If you see no difference, uninstall.

## Going back to hpet

```
sudo systemctl disable --now tscsync-msr tscsync-msr-resume   # permanent
sudo sh -c 'systemctl stop tscsync-msr;
            echo hpet > /sys/devices/system/clocksource/clocksource0/current_clocksource'
                                                              # this session only
```

Per-game flipping (e.g. a GameMode `[custom]` hook) needs a passwordless rule for
writing `current_clocksource`; the package deliberately ships no sudoers file.

## Other boot loaders (manual kernel argument)

```
GRUB:          GRUB_CMDLINE_LINUX_DEFAULT="… tsc=reliable clocksource=hpet"
               sudo grub-mkconfig -o /boot/grub/grub.cfg
systemd-boot:  the options line of the entry, or /etc/kernel/cmdline
               sudo reinstall-kernels      (or: sudo mkinitcpio -P)
Limine, by hand:
               /etc/default/limine: KERNEL_CMDLINE[default]+="… tsc=reliable clocksource=hpet"
               sudo limine-update
```

## Files

| Path | Purpose |
|---|---|
| `/usr/bin/tsc-sync` | upstream tool: `--measure` (read-only) / `--apply` (root) |
| `/usr/lib/tscsync-msr/apply` | align, verify, switch — run by both units |
| `/usr/bin/tscsync-msr-check` | read-only diagnosis |
| `/usr/lib/systemd/system/tscsync-msr.service` | at boot, before `sysinit.target` |
| `/usr/lib/systemd/system/tscsync-msr-resume.service` | after resume (upstream lacks this) |
| `/usr/lib/tscsync-msr/refresh-limine` | regenerates the Limine entry when the drop-in exists |
| `/usr/share/libalpm/hooks/60-tscsync-msr-limine.hook` | runs that script after an install/upgrade |
| `/usr/share/tscsync-msr/limine-entry.conf` | Limine drop-in template (copied by `.install`) |

## Limits (read before trusting it)

- Fixes a **constant** per-core boot offset (the firmware warp), not a drifting TSC.
  If `dmesg` says `Marking clocksource tsc as unstable` because of watchdog
  drift/jitter, the problem is elsewhere — stay on hpet.
- A ~1 s window at early boot is still hpet: userspace cannot align the MSRs earlier.
- Secure Boot must be off (`/sys/kernel/security/lockdown` must not forbid MSR
  writes), otherwise the units fail and fall back to hpet.
- Writing MSR 0x10 taints the kernel with `CPU_OUT_OF_SPEC`; such bug reports are
  routinely ignored upstream — reproduce on hpet first.
- The resume unit has not been exercised on firmware other than the author's.

## Uninstall

```
sudo pacman -Rns tscsync-msr
sudo limine-update      # to drop the argument from the existing boot entry
```
The units are disabled and the package's own Limine drop-in is removed; nothing else
was touched.

## Maintainer notes

Sources are vendored (`tscsync.c`, `LICENSE`) at commit
`0a5a8052bd691be4599b3b63b9cff2ec81fbb387`; following upstream means replacing both
files and updating `_commit` plus their two checksums.

```
makepkg -f
namcap PKGBUILD
makepkg --printsrcinfo > .SRCINFO
```

Publish (fill in `# Maintainer:` first):

```
git clone ssh://aur@aur.archlinux.org/tscsync-msr.git
cd tscsync-msr
cp /path/to/aur/tscsync-msr/{PKGBUILD,.SRCINFO,README.md,tscsync.install,tscsync.c,LICENSE,\
tscsync-msr.service,tscsync-msr-resume.service,tscsync-msr-apply,tscsync-msr-limine.conf,\
refresh-limine,60-tscsync-msr-limine.hook,tscsync-msr-check} .
git add -A && git commit -m "Initial import: tscsync-msr r4.0a5a805-1" && git push
```

Upstream already has PR #1 (`limenode:resume-unit`) covering the resume unit; this
package implements the same idea natively and adds Arch/Limine packaging.
