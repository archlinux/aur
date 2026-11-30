# CachyOS 7.3.6-3 compatibility — 2026-12-01

Candidate: 1.4-2, based on master 07cb4ab. Only 7.3.6-3-cachyos is added;
existing exact targets and unsupported-target rejection remain unchanged.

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
is not a production signing test. Host hooks, runtime loading, reboot behavior,
KP40A input/rumble and KP70 support remain unverified. Do not close #2/#7.

Local raw evidence: /home/robin/workspace/xpad-20261201/{lifecycle/evidence,
evidence-legacy-1.0-1,legacy-comparison.json,offline-tests.log,package.log}.
Historical four-target tests remain historical evidence, not freshly rerun.
