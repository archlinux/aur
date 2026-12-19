# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=metavr-bin
_pkgname=metavr
pkgver=1.12.1.48.12
pkgrel=1
pkgdesc='Meta VR CLI (formerly hzdb): Quest device management, app installs, logs, profiling, Store uploads and an MCP server'
arch=(x86_64)
url='https://developers.meta.com/vr/downloads/package/meta-vr-cli/'
license=(LicenseRef-Meta-Platform-Technologies-SDK)
# A static binary with an embedded adb client: no runtime libraries needed.
optdepends=('android-udev: udev rules that give your user USB access to a Quest'
            'android-tools: an external adb, for METAVR_USE_ADB or METAVR_ADB_PATH'
            'meta-xr-simulator-bin: XR Simulator for Linux, for `metavr xrsim` (alpha 207; metavr asks for 209+)')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Already stripped, and about 100 MB: stripping again or splitting debug info gains nothing.
options=(!strip !debug)
# Each build has its own CDN id. To update, read version, url and sha256 from the
# Linux x86_64 feed: https://www.oculus.com/binary-info/26339444969052064/latest/
# (the same values npm's @meta-quest/metavr bakes into download.js).
_binid=29561010683562127
source=("$_pkgname-$pkgver.zip::https://securecdn.oculus.com/binaries/download/?id=$_binid"
        LICENSE)
sha256sums=('3b57eba1b1dad3f6b5bdae9a01a5def9478be6af4ef951690c110a070c755da2'
            '411a1f6015eccf621d17803aac96342fa79302b17378790a8e2c323fc1a9d7df')

package() {
  # `metavr self-update` cannot replace a root-owned /usr/bin/metavr: update through pacman.
  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
