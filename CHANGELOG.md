# Changelog

All notable changes to the MediaTek MT7927 DKMS package are documented here.

Format: `v<pkgver>-<pkgrel>` where pkgver bumps for driver/patch changes
and pkgrel bumps for PKGBUILD packaging changes.

## [2.19-1] - 2026-12-21

### Driver

- Rebase the `mt76` WiFi and `btusb`/`btmtk` Bluetooth sources from Linux 7.3.5 to 7.4 (tarball sha256 `59e4a449...`, checked against kernel.org's `sha256sums.asc`). Fixes the DKMS build failure on 7.4 kernels: 7.4's mac80211 changed `ieee80211_rx_list()` to take a `struct ieee80211_link_sta *` and dropped `link_valid`/`link_id` from `struct ieee80211_rx_status`, so the 7.3.5 sources stopped compiling against 7.4 headers (`mac80211.c:1319`)
- Drop the two join-ROC backports (`mt7927-wifi-backport-01`, `-02`) and `mt6639-bt-compat-payload-bounds`: 7.4 contains the join-ROC fixes (`6f591a4bb5d9`, `ac22c8c723c6`) and `btmtk_fw_validate_layout()` plus the `%.16s` fix
- `mt7925e` now links `cached_cal.o`, which 7.4 added to the module
- Bluetooth: `btusb.c` is split upstream into `btusb_main.c` and an optional `btusb_qcom.c`; both are staged. On hosts older than 7.3 the core `hci_h4.c` and its header are bundled because `btusb_main.c` calls `h4_recv_skb()` from the core

### Compatibility

- New compat patch `mt7927-wifi-compat-rx-link-sta-for-pre-7.4-kernels` and a header probe (`MT76_OLD_RX_API`), a `devm_kzalloc_obj()` family shim probed on the host header, and updated NAN and `kzalloc_flex` compat patches for the reworked 7.4 NAN code
- WiFi modules compile with 0 errors, 0 warnings and no unresolved mt76 symbols against the 7.4 host and stable 7.3, 7.2, 7.1, 7.0, 6.18 and 6.17 headers. Bluetooth modules compile cleanly against the 7.4 host, a 7.4 tree with `BT_HCIBTUSB_QCOM`, stable 7.3 to 6.17 and mainline v6.8
- On v6.8 the six quirks the 6.8 core lacks are skipped and `mem_is_zero()` is replaced by `memchr_inv()`
- Not verified: any hardware run of the 7.4 base, Ubuntu's own linux-hwe-6.8 header set (mainline v6.8 was used), distro kernels other than the 7.4 CachyOS host, and DKMS releases older than 3.5.1

## [2.18-2] - 2026-11-20

### Packaging

- Fix `makepkg` stopping in `package()` with `ERROR: Kernel tarball not found: linux-7.3.5.tar.xz` when `SRCDEST` is not the PKGBUILD directory, for example `SRCDEST=$HOME/.cache/makepkg/sources` as pikaur builds with. `build()` passed `KERNEL_TARBALL` and `DRIVER_ZIP` to `make sources`, but `package()` ran `make install` without them. The Makefile's stamp depends on the `.PHONY` `check-version` target, so the staging recipe runs again on every `make install` and falls back to a tarball and ZIP in the startdir, which exist only when `SRCDEST` is the startdir. `package()` now passes `MT76_KVER`, `KERNEL_TARBALL` and `DRIVER_ZIP` the way `build()` does. Reproduced with the cache as `SRCDEST` (exit 4 before, exit 0 after, package ships the patched sources), and the layout with the tarball in the startdir still builds. A test in `tests/test_pkgbuild.py` pins that both calls pass the same inputs. The RPM and DEB builds call both targets from one directory and are not affected. Not tested: versions before 2.18-1 under this `SRCDEST`

## [2.18-1] - 2026-11-20

### Driver

- Rebase the `mt76` WiFi and `btusb`/`btmtk` Bluetooth sources from Linux 7.3 to 7.3.5 (tarball sha256 `8f293f83...`, checked against kernel.org's `sha256sums.asc`). 7.3.y has fixed nine commits in these drivers since 7.3.0. The ones that reach a PCIe MT7927 user are the WM2 rx irq mask fix for a NULL dereference in `napi_disable` during a chip reset (`3c287de98388`, CVE-2026-99560), the channel survey fix (`d681a3aee651`), the offload-capability errno truncation (`8275a14a3384`) and an of_node reference leak. The other five are USB, SDIO or a Realtek device ID
- Backport the mainline fix for 4-way handshake timeouts as two patches, `mt7927-wifi-backport-01` (mt7921, adds the `roc_join_held` flag to `struct mt792x_vif`) and `-02` (mt7925). After an association mac80211 calls `mgd_complete_tx()`, which aborted the join remain-on-channel just before message 2 or 3 of the handshake. The adapter then acknowledged nothing the AP sent, and the connection ended with reason 15 (`4WAY_HANDSHAKE_TIMEOUT`). The ROC is now kept until the station is authorized. Upstream measured 34 of 73 failed attempts unpatched against 0 of 40 patched on an MT7922 over PCIe with a WPA3-SAE AP (`6f591a4bb5d9`), and 8 of 84 completed handshakes unpatched against 30 of 30 patched on an MT7925U on 6 GHz (`ac22c8c723c6`). Both are in v7.4-rc1 and not in 7.3.y. This matches the failure reported in #102 and #120. Nobody has reported a run on an MT7927 yet, so whether it fixes those two is unconfirmed
- All other patches apply to 7.3.5 unchanged, with the same two fuzz-2 hunks (`eml-cap-macros`, `linux-6.8`) as on 7.3

### Compatibility

- Both module sets compile with 0 errors and 0 warnings against the headers of stable 6.17.y, 6.18.y, 7.0.y, 7.1.y and 7.2.y and against the 7.3.5 host. Not verified: any hardware run of the 7.3.5 base or of the two backports, hosts that are distro kernels instead of stable heads, and the Ubuntu 6.8 Bluetooth-only path on its original hardware

## [2.17-2] - 2026-10-28

### Packaging

- Fix Arch and CachyOS installs failing with `dkms.conf: line 32: kernelver: DKMS must provide the target kernelver` followed by `Missing dependencies to install module`. Arch's dkms pacman hook sources `dkms.conf` with no `kernelver` set, only to read `BUILD_DEPENDS`, and the `${kernelver:?}` guard added with the Linux 6.8 backport aborted that read, so the hook treated the module as having unmet dependencies and never built it. This broke every pacman-hook install of 2.16-4 and 2.17-1. An empty `kernelver` now falls through to the default, and the gate is unchanged when DKMS provides one. Checked by replaying the hook's `check_dependency()` against the old and new file: the old one fails with the reported message, the new one passes. Not run: a real pacman transaction. A machine stuck on 2.16-4 or 2.17-1 can run `sudo dkms install -m mediatek-mt7927 -v 2.17 -k <kernel>` until it upgrades

## [2.17-1] - 2026-10-28

### Driver

- Rebase the `mt76` WiFi and `btusb`/`btmtk` Bluetooth sources from Linux 7.2 to Linux 7.3 (tarball sha256 `87363c24...`, checked against kernel.org's `sha256sums.asc`). The package's `mt76` shadows the in-tree one, so a user on a 7.2.x stable kernel was running 7.2.0-era `mt76` without the stable fixes since. The 7.3 base carries the DMA queue-index clamp and PCIe error handler that stop `mt76_dma_add_buf` from oopsing when a hung bus reads all ones, which matches the oops in #119, plus the RXDMAD_C descriptor and recycling fixes. It does not carry the channel-switch receive-loss fix for #123, which is posted to linux-wireless but not merged
- Drop `mt7927-wifi-backport-01` and `-02` (cancel pending and on-stop `mlo_pm_work`), both merged upstream. Keep the four AP-mode patches, which still apply unchanged
- Drop the `btusb.c` half of `mt6639-bt-compat-usb-pm.patch`: 7.3 fixes the same leaked runtime PM reference upstream through the `BTUSB_RESET` flag released at disconnect, and keeping a second put would release it twice. The `btmtk.c` half stays. The payload-bounds and `-ENOENT` reset patches still apply, since 7.3 carries neither
- `mt7925.Kbuild` links the new `nan.o`, because 7.3 adds NAN support to the MT7925 driver

### Compatibility

- Three new compat patches let the 7.3 sources build on the 6.17 through 7.2 hosts this package supports. `mt7927-wifi-compat-nan-for-pre-7.1-kernels.patch` builds the NAN code as stubs when the host's `nl80211.h` has no `NL80211_IFTYPE_NAN_DATA`; `mt7927-wifi-compat-regd-obj-aql-for-pre-7.2-kernels.patch` replaces `kzalloc_flex()`/`kzalloc_obj()` with the plain form and guards two Linux 7.2 mac80211 helpers; `mt6639-bt-compat-for-pre-7.3-kernels.patch` replaces the 7.3-only `hci_acl_dlen()` and `__hci_reset_sync()` with local equivalents that behave the same on every host. The `mt6639-bt-compat-for-pre-7.0` patch is rebased for 7.3's changed suspend condition. The WiFi patches are enabled by Kbuild probes of the host headers for the symbol, not the kernel version, so a distro kernel that backported one keeps it
- Verified by compiling both module sets against the headers of 6.17.y, 6.18.y, 7.0.y, 7.1.y and 7.2.y stable and the 7.3 host: 0 errors and 0 warnings on each, and a real `dkms add` and `dkms build` of the staged package on the 7.3 host. Not verified: any hardware run of the 7.3 base, hosts that are distro kernels instead of stable heads, and the Ubuntu 6.8 Bluetooth-only path on its original hardware

## [2.16-4] - 2026-10-28

### Packaging

- Warn at install time when the MT7927 WiFi firmware is missing, on the DEB, RPM and `make install` paths. Only the Arch `.install` script did this, so an Ubuntu or Fedora user whose `linux-firmware` predates MR !1055 installed cleanly and then got `Direct firmware load ... failed with error -2` with no hint why, now that the package no longer ships the WiFi blobs (#120). The check lives in `check-wifi-firmware.sh`, installed beside `dkms-post-remove.sh`, and always exits 0 so it cannot fail an install. It looks for both WiFi blobs as `.bin`, `.bin.zst` or `.bin.xz`
- Includes the Bluetooth-only Linux 6.8 build path from #118 (`BUILD_WIFI=no`, `PREPARE_FIRMWARE=no`, six `mt6639-bt-compat-*` patches). The default package builds the same way as before: sources prepare with no fuzz or rejects and `btusb`/`btmtk` compile warning-free on 7.2.9. Only the author's MSI B850MPOWER on 6.8.0-138-generic has run the Bluetooth-only path, and a real AUTOINSTALL or uninstall of that package has not been run. `dkms.conf` now requires DKMS to provide `kernelver` instead of falling back to `uname -r`

## [2.16-3] - 2026-10-05

### Packaging

- Ship `dkms-post-remove.sh` and declare it as `POST_REMOVE` in `dkms.conf`. DKMS restores the in-tree modules it archived only for modules the conf being removed declares, and `btusb`/`btmtk` are declared only while the Bluetooth build is on. Removing the package after the opt-in was switched off (or after a kernel crossed 7.1) therefore left our copies orphaned under `updates/dkms`, still shadowing the in-tree ones, with the archived originals never restored, and no `btusb` on disk once the orphans were deleted. The hook reads the `.origin` record DKMS writes next to each archived module, puts `btusb`/`btmtk` back, and removes our copy of the same module. It does nothing while another version is still active for the kernel. Checked against DKMS 3.4.3 in a scratch tree; a DKMS that does not write `.origin` leaves it with nothing to restore. An install made before 2.16-3 still needs the order documented in the README (#114)

## [2.16-2] - 2026-10-05

### Packaging

- Fix `PKGBUILD` locating the ASUS driver ZIP by a `.`-relative glob (`${SRCDEST:-.}`) captured while makepkg's working directory is `$srcdir`, then consuming that same string from `build()`'s `make -C "${startdir}"` call - which moves make's working directory one level up before `$(DRIVER_ZIP)` is ever checked. The zip auto-downloads correctly into `$srcdir`; the existence check then looks for it, via the stale relative path, in `$startdir`. Resolve against `$PWD` instead of `.` at all four call sites so the path survives the later `-C` (#115)

### Documentation

- Document that `BT_RAM_CODE_MT6639_2_1_hdr.bin` is built per-vendor rather than universal - two ASUS boards share one hash, two Gigabyte boards share a different one, across four reports in #23 and #116 - and point readers at extracting from their own board's vendor package rather than reusing a hash posted for different hardware
- Document the Ubuntu/Debian initramfs trap: a firmware file swapped under `/lib/firmware/` is silently reverted at the next boot until `update-initramfs -u -k all` runs, since the initramfs carries its own copy (#109)
- Add ASUS ROG STRIX X870-F GAMING WIFI to the supported hardware table (#116)

## [2.16-1] - 2026-09-17

### Driver

- Carry `mt6639-bt-02-no-reset-when-firmware-absent.patch`, which stops btmtk resetting the controller over USB when the Bluetooth firmware fails to load with `-ENOENT`. The retry guard (`BTMTK_FIRMWARE_DL_RETRY`) lives in `btmtk_data`, which is allocated inside the `hci_dev`, and the reset unbinds btusb - so `btusb_disconnect()` frees the object holding the guard, `btusb_probe()` allocates a fresh zeroed one, and "retry once" becomes once per probe, which is once per reset, which never terminates. odouglsantos measured 398 resets in one boot and 1335 in another, one per firmware failure, after which the controller stops answering control transfers until standby power is cut (#23)
- Released so the fix can be installed rather than built. It is **not** primarily a fix for users of this package: the Bluetooth blob is installed unconditionally to `/usr/lib/firmware/mediatek/mt7927/`, which is readable when btusb probes, so the loop does not fire for a normal install and the patch is a no-op there. It matters as something testers can install to confirm the fix before it goes to linux-bluetooth, and as cover for the case where the blob is absent or its path is not yet mounted at probe time
- Note the one behaviour this gives up: where firmware lives on a filesystem mounted after btusb probes, the first reset could buy enough time for the mount to land and the retry then succeeded. odouglsantos measured that winning by 174 ms on an ostree `/var` path. That was timing rather than design, and the answer is to place the firmware where it is readable at probe - `/usr/lib/firmware`, where this package puts it, qualifies
- Bluetooth modules are still skipped by default on kernel 7.1 and newer, so on those kernels this patch only takes effect with `BUILD_BT=yes` in `/etc/mediatek-mt7927-dkms.conf`. Below 7.1 the modules are built by default and carry it automatically
- Upstream submission to linux-bluetooth is held pending a Tested-by. Drop this patch once it reaches the kernel base this package builds from

### Documentation

- Document the order the Bluetooth opt-out has to be done in, because the wrong order removes the system's Bluetooth driver. DKMS archives the in-tree `btusb` and `btmtk` when the opt-in installs ours over them, and it can only restore them while `dkms.conf` still declares them - which stops the moment the opt-in is removed. Disable `BUILD_BT` first and our copies are orphaned under `updates/dkms/` still shadowing the in-tree ones, with the archived originals never restored; delete the orphans then and there is no `btusb` on disk at all, which survives until the next reboot and then does not. Found while exercising the opt-in path on 7.2 for the first time since the gate was added in v2.14-6. `dkms remove --all` must run while the opt-in is still set

## [2.15-1] - 2026-09-17

### Driver

- Backport the two upstream `mlo_pm_work` teardown fixes, which carry CVE-2026-80936 and CVE-2026-89523. The cause is `276a56883257` ("wifi: mt76: mt7925: update the power-saving flow", 2025-03-04), which queues `mlo_pm_work` with a 5 second delay and is present in 6.18, 7.0, 7.1 and 7.2 alike - so every kernel base this package has ever built from carried it, not just the current one. Both fixes landed on mainline 2026-07-31 and are ancestors of v7.3-rc1 but not of v7.2, so the work could still run after teardown, touching freed vif/bss data or queueing onto a workqueue that no longer exists. Because the DKMS module shadows the in-tree driver, installing this package on a 7.2.y kernel that had taken the stable backports actively reverted them, which made the package worse than absent on those kernels
- Regenerate both backports' context against the 7.2 tree with this package's AP-mode patches applied, rather than vendoring the upstream hunks unchanged. Two hunks applied at fuzz 2 otherwise: 7.2 still has `.remove_interface = mt792x_remove_interface` where mainline has `mt7925_remove_interface`, and 7.2 carries an extra `cancel_work_sync(&dev->reset_work)` in `mt7925e_unregister_device()`. Fuzz succeeds silently and the Makefile only aborts on a hard reject, so an upstream-context hunk could have been misplaced by a future tarball bump without failing the build

### Documentation

- Separate the three known causes of a Bluetooth controller vanishing from `lsusb`, and lead with the `journalctl -k` grep that distinguishes them. Missing BT firmware drives btmtk into an unbounded USB reset loop that wedges the chip on an ordinary boot, which affects anyone on a stock distribution who never touched a module; a reboot from Windows leaves the controller in an inherited state; and a local udev rule removing the device is neither (#23, #40, #103)
- Add a udev-rule troubleshooting entry. Two reporters independently lost days to a forgotten rule of their own writing to `remove` or `disable` during coldplug replay, which lands in the same window as firmware load and driver probe and so impersonates a driver fault (#40, #103)
- Document that `kernel.dmesg_restrict=1` makes `dmesg` print nothing without root, so an empty `dmesg | grep` proves nothing, and use `journalctl -k` throughout instead
- Add a diagnostics-collection entry for the ring dumps requested on every stall report, with the two traps that each cost a reporter a round: the phy index increments on every module reload, so a script pinned to `phy0` works exactly once, and Secure Boot implies kernel lockdown `integrity` mode, which returns `EPERM` on every debugfs write on this driver while leaving reads working

## [2.14-6] - 2026-08-21

### Packaging

- Skip building `btusb` and `btmtk` on kernel 7.1 and newer, where MT6639 Bluetooth is native. From 7.1 these modules add only device ID `0489:e156` (not upstream) while replacing the in-tree Bluetooth stack for every device on the system, so the default now favours the users who gain nothing from them. Owners of an `0489:e156` adapter opt back in with `BUILD_BT=yes` in `/etc/mediatek-mt7927-dkms.conf`; they genuinely need the modules, since the ID has to appear in the driver's own `btmtk_mt6639_devs[]` table and cannot be supplied by a `new_id` write (#103)
- Build the DKMS module arrays conditionally rather than declaring them up front. The previous version of this gate skipped the Bluetooth build but still listed `btusb` and `btmtk` in `BUILT_MODULE_NAME`, so DKMS looked for modules that were never produced and the install failed; that is why the gate was removed in v2.12-1 (#85). Modules that are not built are now not declared
- Warn on install and upgrade when an `0489:e156` device is present and the opt-in is not set, so nobody loses Bluetooth silently
- Teach test-driver.sh that an in-tree `btusb` is the expected state on 7.1+. It previously required every module to come from DKMS and would otherwise have reported `btusb is built-in (DKMS module not loaded)` as a failure on exactly the configuration this release makes the default

## [2.14-5] - 2026-08-21

### Packaging

- Drop the WiFi blobs from the RPM `%files` list. v2.14-4 stopped installing them but the spec still required them, so `rpmbuild` failed on the missing files and that release shipped a DEB with no RPM. The Arch build does not read the spec, so a local `aurgen` could not catch it; `make rpm` does and is the check to run when the installed file set changes

## [2.14-4] - 2026-08-21

### Packaging

- Stop installing the MT7927 WiFi firmware. MediaTek's own build reached linux-firmware via MR !1055, and the kernel's firmware loader tries the uncompressed name before the `.zst`, so the copy this package installed silently shadowed a newer vendor blob with one extracted from a Windows driver ZIP. On a current system that meant loading a June 2025 build (`20250606201037`) in place of `20260414134255`. The Bluetooth blob is still installed, because linux-firmware only takes vendor blobs from the copyright holder and MR !946 was closed on those grounds (reported by Username2481632, #104)
- Warn on upgrade when no WiFi firmware is present from either source, since removing the bundled copy on a machine whose linux-firmware predates !1055 would otherwise take out the connection needed to fix it
- Correct the firmware version claimed in the README and CHANGELOG. Both said ASUS 5.7.0.5659 had been bundled since v2.12; `_driver_filename` was never repointed and every release since has shipped the earlier V5603998 build

## [2.14-3] - 2026-08-21

### Packaging

- Carry `pkgrel` into the RPM and DEB version strings. Both packagers read the version from `dkms.conf`, which has no release number, and then hardcoded `-1`, so every release of a given `PACKAGE_VERSION` produced identically-named artifacts. dnf and apt compare version strings, so users on those channels were never offered an upgrade between, say, 2.12-1 and 2.12-2, or 2.14-1 and 2.14-2 - which meant the testmode build fix could not reach the Debian and Fedora users who need it. Both scripts now read `pkgrel` from the PKGBUILD that release.sh bumps, and the spec honours it via `_pkg_release` (this is the mislabelling xgeetx hit in #89)

## [2.14-2] - 2026-08-21

### Packaging

- Build `testmode.o` when the host kernel sets `CONFIG_NL80211_TESTMODE=y`. The package names its objects explicitly rather than reusing upstream's Makefile, and the three lists had never carried the config-gated testmode object, so on such kernels (Debian/Liquorix, and commonly Fedora and Ubuntu) modpost failed with `mt76_testmode_tx_pending`, `mt7921_testmode_cmd/dump` and `mt7925_testmode_cmd/dump` undefined. The gating now matches upstream verbatim, so the object is compiled exactly when the kernel that will load it expects those symbols (reported by Lark456, #100)

## [2.14-1] - 2026-08-20

### Driver

- Rebase the bundled mt76 WiFi and btusb/btmtk source onto the kernel 7.2 tarball (from 7.1.3)
- Drop the 28 backported MT7927 patches: Sean Wang's full MT7927 (Filogic 380) series landed in mainline 7.2, so MT7927 WiFi (PCIe and USB), the WFSYS reset, the is_connac3 conversion, the common DMA queue helpers, BSS band sync, MBMC/CNM handling, 320 MHz EHT, and the txpower/BA fixes now come from the tarball source directly
- Reduce the numbered WiFi patch set to the 4 AP-mode additions not yet upstream: missing HE AP PHY capabilities, STA_REC_MURU TLV for AP mode, STA_REC_TX_PROC TLV, and STA fallback recovery in the TX free path
- Keep the single BT patch adding the HP EliteMini BT ID (0489:e156, #87), which is still not upstream in 7.2

### Packaging

- Bump `_mt76_kver` to 7.2 and move the DKMS base branch to the v7.2 tag; the prior 7.1.3 base is preserved as dkms-base-713
- Retain the pre-7.1 action-frame and pre-7.0 kzalloc_flex / kmalloc_obj compat shims so the 7.2 source still builds on host kernels back to 6.x
- Fix the ASPM check in test-driver.sh to read the kernel's `l1_aspm` sysfs bit instead of grepping dmesg. Upstream's `mt76_pci_disable_aspm()` returns early without logging when ASPM is already off, so after any module reload the probe message is absent and the old check reported a false `FAIL ... upgrade package` even though L1 was disabled. The check now also scopes itself to the MT7927 IDs upstream actually disables ASPM for (0x7927/0x6639/0x0738), so a plain MT7925 is no longer failed for behaviour that is correct by design, and no longer trusts `pcie_aspm=off` on the cmdline, which stops the kernel touching existing hardware state rather than clearing it
- Abort `make sources` when a patch fails to apply. Both patch loops ran as a single shell command, so make only saw the last iteration's exit status and a failed patch left the build to continue silently - a fuzz-failing compat shim would have produced a package that builds on the maintainer's kernel and breaks on everyone else's
- Add a pre-7.2 compat shim for the renamed EML capability macros. Kernel 7.2 dropped the "SR" infix from `IEEE80211_EML_CAP_EMLSR_PADDING_DELAY` and `IEEE80211_EML_CAP_EMLSR_TRANSITION_DELAY`, and the 7.2 mt7925 source uses the new names, so building against any pre-7.2 host header failed with "use of undeclared identifier". The shim defines the new names when the host does not provide them, keyed on the macro rather than a version comparison so distro backports are handled. The 7.2 source plus this shim is verified building all 9 modules against 6.18 LTS and 7.1.8 headers as well as the native 7.2 host, so one package serves every supported kernel

## [2.13-1] - 2026-07-05

### Driver

- Rebase the bundled mt76 WiFi source onto the kernel 7.1.3 tarball (from 7.1.1)
- Adopt Sean Wang's upstream MT7927 series from wireless-next, replacing the ad-hoc MT7927 patches with the reviewed upstream commits: is_connac3 conversion, MT7927 WFSYS reset, common DMA queue helpers, MT7927-specific PCIe DMA, BSS band sync, MBMC event handling, CNM ops, and full MT7927 PCIe support
- Fix a probe-time kernel oops on the TP-Link BE9300 (Foxconn 105b:e104) card: the previous snapshot carried only a subset of the MT7927 PCIe bring-up, so a CONN_ON_LPCTL register write reached an unmapped offset. The complete upstream PCIe init path resolves it (Reported-by: xgeetx, #89)
- Add MT7927 USB support (new; the driver was PCIe-only before)
- Drop three ad-hoc TX-power patches (reported-3-dBm fix, AP-mode TX power, valid-BSS TX power): the upstream series now caches `txpower_cur` and reports per-vif-link power. Verified `iw` still reports the correct 23 dBm on 7.1.3 hardware
- Pull in the upstream mt7925 stability fixes that ride with the series (link-specific STA removal, inactive-BSS deactivation tolerance, BA state kept in the primary WCID)

### Packaging

- Fix gen-dkms-patches.sh to number patches sequentially by commit order and strip any `wifi: mt76: <subsys>:` subject prefix, so the Makefile's sorted glob applies them in git order

## [2.12-2] - 2026-06-25

### Driver

- Add patch 20: track valid BSS TX power before reporting (Komzpa, PR #83). `iw` reported `txpower 0.00 dBm` before the first `BSS_CHANGED_TXPOWER` event (after a reload or while disconnected), because the stored per-BSS power was still zero. Track whether it has been received and fall back to `hw->conf.power_level`, then the channel regulatory max, until it has. Complements patch 14, which sets the reported `txpower_cur`.

## [2.12-1] - 2026-06-25

### Driver

- Rebase the bundled mt76 WiFi source onto the kernel 7.1.1 tarball (from 7.0)
- Drop the MT7902 WiFi 6E patch: support is upstream as of kernel 7.0 and now ships straight from the tarball
- Reduce the Bluetooth patch set to one: MT6639/MT7927 support, the ISO interface fix, every device ID, and MT7902 (hw_variant 0x7902, USB ID 13d3:3579) are all upstream in 7.1.1
- Add Bluetooth USB ID 0489:e156 (HP EliteMini), the only MT6639 ID not yet upstream (Reported-by: majkm4, #87)
- Add a Linux 7.1 action-frame API compat shim so the 7.1.1 WiFi source still builds on 6.17-7.0 hosts (based on Komzpa's PR #70)
- Add Bluetooth compat for pre-7.0 hosts: kmalloc_obj/kzalloc_obj fallback and a version-guarded hci_discovery_active call (exported only since 7.0)
- Always build the btusb/btmtk DKMS modules rather than skipping them when the host kernel already has native MT6639, which left DKMS expecting modules that were never built (#85)

### Firmware

- Update bundled firmware to ASUS 5.7.0.5659 (= Station-Drivers 26.30.3.61): reduces TX retry from ~35% to ~0.95% at 320 MHz. **Correction (2026-08-21): this never shipped.** `_driver_filename` was never repointed, so v2.12 through v2.14-3 all bundled the earlier V5603998 build (`20250606201037`). See the 2.14-4 entry

### Documentation

- Add a top-level GPL-2.0-only LICENSE file (#78)
- Add ASUS ROG Crosshair X870E Extreme (14c3:6639 / 13d3:3588) and X870E Glacial to the hardware table
- Add ProArt X870E-Creator WiFi (rev 2, MT7927, 0489:e13a / 14c3:7927) to hardware table
- Add Gigabyte X870E Aero X3D Dark Wood to hardware table
- Add Ubuntu 26.04 (kernel 7.0+) to tested distributions
- Document EHT path overhead workaround (`disable_eht=1`) and expected throughput delta
- Document firmware rollback procedure using systemd oneshot timer
- Note v25.030.x firmware branch does not fix TX retransmissions; 26.30.x branch required
- Add DKMS module location note for non-Arch distros

## [2.11-1] - 2026-04-15

### Driver

- Add AP mode patches: HE AP PHY capabilities, MURU TLV, TX_PROC TLV, TX power display fix (STA and AP)
- Add WA BA routing for improved AMPDU/AMSDU throughput (92% 3-MSDU ratio at 80 MHz)
- Add compat patches for pre-7.0 kernels: `kmalloc_obj` in btusb, `kzalloc_flex` in mt76
- Bump kernel source tarball to v7.0

### Scripts

- Add MT7927 AP mode benchmark script and client prep script
- Improve AP benchmark reliability; release.sh branch guard and ERR trap rollback
- Narrow gen-dkms-patches.sh glob to numbered patch files only
- test-driver: kill hostapd before module reload; fix ASPM-disabled detection

## [2.10-1] - 2026-04-01

### Driver

- Rebase MT6639 Bluetooth DKMS patches on updated btmtk (BT v5 rebase)

### Scripts

- Fix build-check.sh to capture real make exit code
- Fix CI: pass tag via env var to prevent shell injection
- Fix firmware extraction: add bounds check and case-insensitive zip detection
- Fix RPM spec: remove duplicate `%dir` entry
- Add `CLEAN` directive to dkms.conf for out-of-tree build cleanup
- test-driver: renumber section headers sequentially

## [2.9-1] - 2026-03-26

### Driver

- Split BT monolithic patch into 8 per-commit patches (matching upstream series)
- Scope CHIPID workaround to VID/PID table (per Sean Wang's review)
- Rename BT firmware path from mt6639/ to mt7927/ (per upstream convention)
- Add MODULE_FIRMWARE declaration for initramfs discovery
- Add Nitin Gurram's Tested-by for MSI X870E Ace Max (0489:e110)
- Bump kernel source to 6.19.10

### Scripts

- Add build-check.sh: verify each commit in a series builds independently
- test-driver: require root, add BT module checks, improve reload robustness
- test-driver: wait for firmware init and NetworkManager reconnection after reload
- release.sh: handle pre-set version without failing on empty commit

### Packaging

- Fix RPM spec: BT firmware path mt6639 -> mt7927

## [2.8-1] - 2026-03-25

### Driver

- Add CHIPID=0x0000 workaround for MT6639 BT firmware
- Update BT patch with ISO interface fix and hunk corrections
- Refine MT7927 WiFi patch series for upstream submission correctness
- Extend airoha_offload.h compat stub with DMA descriptor types

### Scripts

- Add gen-dkms-patches.sh --rebase flag for automated DKMS branch updates
- Add verify-patches.sh: per-file polarity-aware cross-check with staleness detection
- Add version consistency check (make check-version)
- gen-dkms-patches.sh: auto-detect upstream branch via git for-each-ref
- push-aur.sh: filter by blob type instead of named exclusions
- release.sh: remove install file dependency, reorder push sequence
- test-driver: add missing BT USB ID 0489:e110

### Packaging

- Avoid hardcoded version in dkms pre_remove hook
- RPM: derive version from dkms.conf instead of hardcoding in spec

### Documentation

- Clarify MLO status and add router configuration advice

## [2.7-1] - 2026-03-20

### Driver

- Add airoha_offload.h compat stub for kernels 6.17-6.18

### Packaging

- Bump to v2.7 with compat header fix

### Other

- Add push-aur.sh for filtered AUR pushes
- Update README for v2.6 release

## [2.6-1] - 2026-03-20

### Driver

- Fix false PASSED result in test-driver.sh when checks actually fail

### Packaging

- Add RPM and DEB packaging (make rpm, make deb)
- Add GitHub Actions release workflow for automated builds on tag push
- Bump to v2.6 (kernel 6.19.9)

### Documentation

- Add AI attribution note
- Add Gigabyte Z790 Elite X WiFi7 and MSI X870E ACE MAX to supported hardware
- Add distro-agnostic install instructions and community ports

## [2.5-1] - 2026-03-19

### Driver

- Refactor patch series for upstream submission

### Other

- release: Validate remote URLs before push

## [2.4-1]

### Driver

- Add USB ID 0489:e110 for MSI X870E Ace Max

### Packaging

- Distro-agnostic Makefile-based build system (make download, make sources, make install)

### Other

- Add automated release script
- Update README with known issues, fixes, and upstream status

## [2.3-1] - 2026-03-06

### Driver

- Remove GitHub reporter/tester attribution from ASPM patch
- Rebase patch series onto updated kernel tree

### Other

- Exclude .github/ from AUR pushes (server-side hook rejects subdirectories)

## [2.2-1] - 2026-03-06

### Driver

- Add WiFi modules and auto-download support
- Add MT6639/MT7927 WiFi support via mt7925e driver patches
- Add 320MHz EHT bandwidth support
- Fix stale pointer comparisons in MLO link teardown
- Add USB IDs: 13d3:3588 (ASUS X870E-E), 0489:e116 (TP-Link TBE550E)
- Add Tested-by tags from community testers

### Packaging

- Switch to kernel tarball for source (avoid kernel.org CGI rate limits)
- Rename mt6639 to mt7927 in patches, PKGBUILD, and scripts

### Testing

- Add EHT/WiFi 7 capability and channel width checks
- Improve data path check robustness and failure tracking

### Documentation

- Add CHANGELOG, roadmap, and supported hardware table
- Add Gigabyte X870E Aorus Master X3D to supported hardware
