# CachyOS 7.3.6-3 compatibility — 2026-12-01

Release 1.4-2 adds the exact `7.3.6-3-cachyos` target. The build evidence below was collected before release from the candidate based on `07cb4ab`.

## Published package and host observations

On December 1, 2026 (UTC+8), the AUR RPC returned `1.4-2`. At AUR commit `315164c1902ed73d930b0454df2754279efd4099`, `PKGBUILD`, `.SRCINFO` and all ten declared inputs matched GitHub merge `b6d40a87b9206e37e714fccdc8fc3bdb299db5dd` and the tested tree byte for byte. The AUR README files at that commit still described 1.4-1. [AUR package](https://aur.archlinux.org/packages/xpad-beitong-dkms) · [GitHub PR #9](https://github.com/675076143/xpad-beitong-dkms/pull/9)

On the host, pacman upgraded `1.0-2` to `1.4-2` and DKMS reported `xpad-beitong/1.4` installed for `7.3.6-3-cachyos`. Both the selected `updates/dkms/xpad.ko.zst` and `/sys/module/xpad/srcversion` reported `01E6177868900E25C41CFFB`. The initramfs hooks completed for the regular, LTS and RC kernels. Only the regular kernel matched this release's DKMS selection on this host.

The KP40A receiver enumerated as `20dd:5127` while idle and `20bc:5127` when paired. The game interface bound to `xpad`, the companion interface to `usbhid`. The evdev node advertised buttons, stick and trigger axes and `FF_RUMBLE`. The operator felt both one-second main-motor effects, tested separately with a two-second gap. Trigger rumble was outside this test. Two 30-second input captures recorded zero key or axis changes. Button, stick and trigger input, reconnect, warm reboot and cold boot still require separate observations. [Input capture](https://github.com/675076143/xpad-beitong-dkms/issues/7#issuecomment-7285335592) · [Physical rumble confirmation](https://github.com/675076143/xpad-beitong-dkms/issues/7#issuecomment-7285379987)

Two later captures (90 and 120 seconds) watched for the `20bc:5127` game interface bound to `xpad`. Neither saw a matching event node. The receiver was observed as `20dd:5127` before and after capture. The input test still requires the operator to wake the controller and exercise the controls while its game interface is active.

## Reproducing the released build

From the GitHub checkout, `python tests/validate_local.py /path/to/new-evidence 7.3.6-3-cachyos` rebuilt 1.4-2 from the declared package inputs. The three offline tests passed. The isolated DKMS build produced the target vermagic and the same `01E6177868900E25C41CFFB` srcversion observed on the host. The deliberately unsupported release returned DKMS status 77. The isolated install tree stayed empty.

## Separate LTS and RC experiments

The table records experiments outside the six targets in the published package. The cached CachyOS kernel and headers archives for both releases passed signature checks. Each installed stock `xpad.ko.zst` matched the file in the signed archive. Rebuilding each tag's unmodified `xpad.c` reproduced the packaged stock `srcversion`. The existing Beitong patch applied with zero fuzz to each target's own snapshot, preserving the input-device IDs added upstream.

| Exact kernel / stock source | Toolchain | Stock `srcversion` | Experimental patched `srcversion` |
|---|---|---|---|
| [`6.18.65-1-cachyos-lts`](https://github.com/CachyOS/linux/blob/149d5fea55ff540ee1a286e1cfe0715370a21ca3/drivers/input/joystick/xpad.c) | GCC 16.2.1, BFD | `E9F89B30A40E7B5D62C4656` | `49240BEB854C461A121A603` |
| [`7.4.0-rc4-1-cachyos-rc`](https://github.com/CachyOS/linux/blob/5e5c124006104dcfa9be90a1f797955fbfa90e5f/drivers/input/joystick/xpad.c) | Clang 23.1.5, LLD, ThinLTO | `CEF3544432751C0DE21DA13` | `139438746CF18BA1F7EFB80` |

A copy of the module sources with two additional exact mappings passed `dkms build`, `install` and `remove` in an isolated root. For both targets, `modinfo` selected the patched module after installation and the stock module after removal. Both restored files matched their original SHA-256. The first fixture lacked a module index; the complete run used a fresh fixture with `depmod` run on the stock modules before installation. The experiment covered DKMS transactions with unsigned test modules. Packaging, boot-time loading and controller operation on these two targets remain untested.

## Isolated package validation

The installed headers report 7.3.6-3-cachyos, clang 23.1.5, LLD, ThinLTO.
Cached linux-cachyos and linux-cachyos-headers 7.3.6-3 x86_64_v4 archives
both pass pacman-key detached verification with trusted CachyOS fingerprint
882DCFE48E2051D48E2562ABF3B607488DB35A47.
The signed kernel .BUILDINFO records PKGBUILD SHA256
93c687693aa23dd21c34f0bfd0a69d6b23839f55c7339841c0acdd035fab545a.
This is not a claim that the downloaded moving recipe reproduces that hash.

The CachyOS/linux cachyos-7.3.6-3 tag's drivers/input/joystick/xpad.c
has Git blob d2eb48d98fead7d89eb3e45613a52176c4fa5fad and SHA256
d3d9500cac4a59aad0a6bfe1d064e5a4c16cfc18d928f4bf6f69f6fd51511176,
byte-identical to the existing 7.3.4 snapshot. Its existing reviewed patch
is reused. Downloaded source was read, not executed as a build script.
Package signatures authenticate cached binaries, not this separate tag fetch.

Three offline tests pass: source checksums/repeat preparation/stock fixes,
exact target/source/compiler/override selection, and SRCINFO/DKMS allowlist.
Actual pacman/DKMS transactions in a bubblewrap alternate root pass:
1.4-2 installation, metadata fixture 1.4-3 upgrade, removal, and separate
historical 1.0-1 and local 1.0-2 migrations to 1.4-2 followed by removal.
The candidate compiles and installs for the exact target with matching
vermagic. Both removal paths restore fixture stock module bytes exactly.
Legacy 1.0-2 has identical script/source inputs to 1.0-1 but different
metadata and package-owned precompiled module path; both archives were
reviewed separately. The old PKGBUILD was not executed.

The initial runner was interrupted during legacy migration and resumed after
confirming no process remained and removing only the fixture database lock.
A subsequent evidence-directory collision interrupted 1.0-2 collection;
the already-installed fixture was resumed through migration/removal.
Final resumed runners returned 0. Earlier 1.0-1 evidence was copied aside.
These are resumed transactions, not an uninterrupted clean pipeline run.

Isolation: independent namespaces, read-only host /usr and headers, writable
fixture package database/modules/DKMS/source paths; no host input devices,
no /sys/module, CAP_SYS_MODULE dropped. Legacy loader commands were intercepted.
No candidate loader calls were observed. Fixture-only unsigned module policy
does not exercise production signing policy. The host observations above cover one
running kernel and one KP40A. KP70C1 evidence is tracked separately in [issue #2](https://github.com/675076143/xpad-beitong-dkms/issues/2).

The earlier four-target package transactions are recorded in the [1.4-1 validation](https://github.com/675076143/xpad-beitong-dkms/blob/master/ARCH-RELEASE-VALIDATION.md).
