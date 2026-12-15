# ath11k-2ghz-ch13-dkms

ath11k rebuilt via DKMS with a small patch that unlocks 2.4 GHz channels 12-13
on Qualcomm WCN6855 / QCNFA765 cards (`ath11k_pci`, PCI `17cb:1103`) whose
firmware is stuck in the US regdomain.

Original report, patch and DKMS setup by **grigorianworks**:
https://bbs.archlinux.org/viewtopic.php?pid=2311612

## Symptoms

- Networks on 2.4 GHz channel 12/13 can't be joined (iwd: `connect-failed,
  status: 1`; NetworkManager: `association took too long` / `ssid-not-found`).
- `iw reg get` shows `phy#0 (self-managed)` with `country US: DFS-FCC`.
- `iw phy | grep -E '\[1[23]\]'` shows both channels `(disabled)`.
- dmesg:

      ath11k_pci 0000:02:00.0: Failed to set the requested Country regulatory setting
      ath11k_pci 0000:02:00.0: failed to process regulatory info -22

- `iw reg set XX` and `WIRELESS_REGDOM` in `/etc/conf.d/wireless-regdom` have
  no effect. The firmware rejects the country change itself, so a kernel with
  `CONFIG_ATH_REG_DYNAMIC_USER_REG_HINTS` doesn't help either.

## How it works

ath11k builds the cfg80211 regdomain from the rule list reported by the
firmware. The patch extends the 2.4 GHz rule from 2472 to 2482 MHz on the host
side and clears `NO_IR`. The firmware then scans and associates on channels
12-13 normally.

On every kernel update DKMS fetches the pristine ath11k sources for that
kernel from git.kernel.org (~2.5 MB) and applies the patch, so network access
is needed then. If fetching or patching fails, the stock module is used.

## Usage

    sudo modprobe -r ath11k_pci ath11k && sudo modprobe ath11k_pci
    iw phy | grep -E '\[1[23]\]'                    # no longer (disabled)
    cat /sys/module/ath11k/parameters/unlock_2ghz_ch13   # Y

Disable without uninstalling: `ath11k.unlock_2ghz_ch13=0`.

The module is unsigned and out-of-tree, so the kernel gets tainted (OE).
With Secure Boot enforcing module signatures you need to sign it yourself.

**Legal note:** channels 12-13 are allowed in most of Europe, Ukraine, Russia
and many other countries, but not in the US/Canada. Only use this where they
are legal.

## Affected laptops

Confirmed (channels 12-13 disabled, `iw reg set` has no effect, fixed by this
package):

| Laptop | PCI subsystem | Firmware | Source |
|---|---|---|---|
| Lenovo ThinkPad T16 Gen 2 (AMD, 21K8) | `17aa:9309` | WLAN.HSP.1.1-03125...3.6510.41 | tested by the maintainer |
| Unknown (Foxconn module, likely HONOR MagicBook) | `105b:e0cc` | WLAN.HSP.1.1-03125...3.6510.41 | [Arch forums](https://bbs.archlinux.org/viewtopic.php?pid=2311612) |

Same `failed to process regulatory info -22` errors reported, channels 12-13
not checked (likely affected):

| Laptop | Source |
|---|---|
| Lenovo ThinkPad X13 (AMD) | [Arch forums](https://bbs.archlinux.org/viewtopic.php?id=295273) |
| Lenovo ThinkPad T14 Gen 4 (AMD) | [Arch forums](https://bbs.archlinux.org/viewtopic.php?id=295273) |
| Lenovo ThinkPad T16 Gen 1 (AMD, 21CH) | [Red Hat bugzilla](https://bugzilla.redhat.com/show_bug.cgi?id=2193110) |
| Lenovo ThinkPad L16 (21L7) | [Ubuntu discourse](https://discourse.ubuntu.com/t/kernel-crash-lenovo-qcnfa765-ath11k-pci-when-attching-to-certain-networks/50565) |

If your laptop is affected (or not), please leave a comment on the AUR page
with the model, `lspci -nnvd 17cb:1103 | grep Subsystem` and the firmware line
from `dmesg | grep fw_version`.
