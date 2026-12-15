# Maintainer: vgavro <vgavro at gmail dot com>
# Contributor: grigorianworks (original patch and DKMS setup)
#
# Some Qualcomm WCN6855 / QCNFA765 cards (ath11k_pci, 17cb:1103) are stuck in
# the US regdomain: the firmware rejects any other country with -22, so
# `iw reg set` and WIRELESS_REGDOM have no effect and 2.4 GHz channels 12-13
# stay disabled. Networks on those channels can't be joined.
#
# This package rebuilds ath11k via DKMS with a small patch that extends the
# 2.4 GHz rule reported by the firmware up to 2482 MHz on the host side.
# The firmware then scans and associates on channels 12-13 normally.
#
# Original report, patch and DKMS setup by grigorianworks:
#   https://bbs.archlinux.org/viewtopic.php?pid=2311612
#
# On every kernel update DKMS fetches the pristine ath11k sources for that
# kernel from git.kernel.org (~2.5 MB), so network access is needed then.
# If fetching or patching fails, the stock module is used.
#
# Disable without uninstalling: ath11k.unlock_2ghz_ch13=0
# Only use where channels 12-13 are legal (most countries except US/Canada).
# See README.md for the list of affected laptops.

pkgname=ath11k-2ghz-ch13-dkms
pkgver=1.0.0
pkgrel=1
pkgdesc='ath11k (WCN6855) patched via DKMS to unlock 2.4 GHz channels 12-13 on cards stuck in the US regdomain'
arch=('any')
url='https://bbs.archlinux.org/viewtopic.php?pid=2311612'
license=('GPL-2.0-only')
depends=('dkms' 'curl' 'patch')
install=${pkgname}.install
source=(
  'ath11k-2ghz-ch13.patch'
  'dkms.conf'
  'fetch.sh'
  'Makefile'
)
sha256sums=(
  '1adf3da268eb70b4eaa79da7baa59d252f319b947e6fcdb284b496185c990aee'
  '0ade76aa45cf624275991ae7412c2af7687e1c7e7f90b5da00d33122bd04bdf6'
  '2954f63340e74027f2b9cfda5d05f3a67dea1a4cd12a683b3a8285a8beaa265b'
  'eb4d0be80d82b010c296a9dc18be8ce1035578eeec93d4e35ae463a0d6bc1782'
)

package() {
  local dst="${pkgdir}/usr/src/${pkgname%-dkms}-${pkgver}"
  install -Dm644 ath11k-2ghz-ch13.patch Makefile -t "${dst}"
  install -Dm755 fetch.sh -t "${dst}"
  sed "s/@PKGVER@/${pkgver}/" dkms.conf > "${dst}/dkms.conf"
}
