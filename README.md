# xpad-beitong-dkms

[简体中文](README_zh_CN.md)

`xpad-beitong-dkms` packages Zixing Liu's Beitong KP-series GIP initialization patch for Arch Linux and CachyOS. **1.4-2 is published on the [AUR](https://aur.archlinux.org/packages/xpad-beitong-dkms).** The AUR page points to this GitHub project for source and issues. To build the released package, clone `https://aur.archlinux.org/xpad-beitong-dkms.git` and run `makepkg` with the dependencies below.

## Release scope and sources

The package pins three stock `xpad.c` snapshots from Linux 7.3.3, 7.3.4 and 6.18.60. `makepkg` verifies SHA-256 checksums and applies the corresponding Beitong patch with zero fuzz. The stock `xpad.c` for `7.3.6-3-cachyos` matches the 7.3.4 snapshot byte for byte. DKMS selects the prepatched source by exact kernel release. See the [source record](SOURCES.md) and the [7.3.6 comparison](VALIDATION-7.3.6.md).

## Build and lifecycle

On Arch/CachyOS, install DKMS, `patch` and headers matching each intended target kernel. Clang-built targets also need Clang, LLVM and LLD; GCC-built targets need the matching GCC/binutils toolchain. Kernel configuration determines which kernel features are compiled into the driver.

Build the package with `makepkg`. It contains only seven files under `/usr/src/xpad-beitong-1.4/`: three prepatched snapshots in `sources/`, `Kbuild`, `Makefile`, `dkms.conf` and the pinned source/attribution record `SOURCES.md`. There is no host-specific `.ko`, custom `.install` hook or modprobe configuration.

Arch's DKMS pacman hooks handle registration, rebuild, installation and removal during package transactions. Review `dkms status` for each kernel you plan to boot. On a running kernel, `modinfo -F srcversion xpad` identifies the selected on-disk module and `/sys/module/xpad/srcversion` identifies the loaded module when present.

The Makefile wrapper reads the **target** `KDIR/.config`: `CONFIG_CC_IS_CLANG=y` selects `LLVM=1`, and `CONFIG_CC_IS_GCC=y` selects GCC. Unknown configuration fails explicitly. `KVER` must be an allowed release and match the target header release. A separate `Kbuild` prevents DKMS's `KERNELRELEASE` argument from bypassing the wrapper. `KVER` defaults to the running kernel only for direct manual builds; DKMS supplies its own target header directory and release.

Explicit `LLVM=...` and command-line `CC=...` overrides are passed through. `XPAD_LLVM=...` takes precedence even over LLVM arguments appended by DKMS (empty means GCC). Overrides do not establish compatibility with a mismatched kernel toolchain.

## Validation

1.4-2 selects the following exact x86_64 releases. DKMS skips unlisted releases, including `6.18.65-1-cachyos-lts` and `7.4.0-rc4-1-cachyos-rc`.

| Target headers | Compiler selection | Validation |
|---|---|---|
| `7.3.6-3-cachyos` | Clang 23.1.5, LLD, ThinLTO | 1.4-2 isolated lifecycle, host upgrade from 1.0-2 and module load |
| `7.3.4-1-cachyos` | Clang 23.1.5, LLD, ThinLTO | 1.4-1 isolated lifecycle (kernel built with Clang 23.1.4) |
| `6.18.60-2-cachyos-lts` | GCC 16.2.1, binutils | 1.4-1 isolated lifecycle |
| `7.3.4-arch1-2` | GCC 16.2.1, binutils | 1.4-1 isolated lifecycle with signed Arch inputs |
| `7.3.4-zen2-2-zen` | GCC 16.2.1, binutils | 1.4-1 isolated lifecycle with signed Arch inputs |
| `7.3.3-1-cachyos` | Clang 23.1.4, LLVM, ThinLTO | Historical 1.2 compile |

The isolated lifecycle covers package installation, upgrade, removal and restoration of the stock module. For commands and results see the [1.4-2 validation](VALIDATION-7.3.6.md), the [1.4-1 transactions](https://github.com/675076143/xpad-beitong-dkms/blob/master/ARCH-RELEASE-VALIDATION.md) and the [1.2 build record](https://github.com/675076143/xpad-beitong-dkms/blob/master/VALIDATION.md).

In a checkout of the [GitHub repository](https://github.com/675076143/xpad-beitong-dkms), run `python tests/test_package.py` for the offline packaging and compiler-selection checks.

With matching headers installed, run `python tests/validate_local.py /path/to/new-evidence 7.3.6-3-cachyos` to build the package and its kernel module in a new evidence directory. Specify each kernel to test. Omitting kernel arguments requests every target in the table.

## Device status

On December 1, 2026, a KP40A on `7.3.6-3-cachyos` changed from idle receiver `20dd:5127` to active `20bc:5127`. The game interface bound to `xpad`, and the live `srcversion` matched the 1.4-2 disk module. The operator felt both the strong and weak main-motor effects. The gamepad advertised buttons, axes and rumble. Button, stick and trigger events, reconnect, warm reboot and cold boot still need verification. [Hardware observations in issue #7](https://github.com/675076143/xpad-beitong-dkms/issues/7#issuecomment-7285379987)

The patch also lists `20bc` IDs `5125–5128`, `512f–5130`, `5133–5134`, `5145–5146`, `5149–514a`, `5150–5155`, `5158–5159`, `515b–5160` and `5169–516a`. The observation above covers `20bc:5127`.

[Issue #2](https://github.com/675076143/xpad-beitong-dkms/issues/2) reports KP70C1 Mint as `20dd:518b` while idle and `20bc:518b` while active. The reporter supplied USB descriptors and found that manually adding the ID did not restore operation. KP70C1 support still needs evidence of the active driver binding, input events and device initialization on that model.

The [KP70C1 test plan](https://github.com/675076143/xpad-beitong-dkms/blob/master/KP70C1-VALIDATION.md) and [protocol investigation](https://github.com/675076143/xpad-beitong-dkms/blob/master/docs/runtime-investigation.md) describe the evidence needed from that model. Thanks to ilevnn for the GCC, source-packaging and reboot reports in [PR #3](https://github.com/675076143/xpad-beitong-dkms/pull/3), [PR #4](https://github.com/675076143/xpad-beitong-dkms/pull/4) and [PR #5](https://github.com/675076143/xpad-beitong-dkms/pull/5), to MrDreadWolf for the KP70C1 captures in [issue #2](https://github.com/675076143/xpad-beitong-dkms/issues/2), and to EvernightFedora for the Fedora patch references in [issue #1](https://github.com/675076143/xpad-beitong-dkms/issues/1).
