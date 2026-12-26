# Maintainer: Project maintainers
pkgname=keylightd-tray-bin
pkgver=0.2.3
pkgrel=1
pkgdesc='System tray controls for lights managed by keylightd'
url=https://github.com/jmylchreest/keylightd
arch=(aarch64 x86_64)
license=(MIT)
depends=(gtk3 webkit2gtk-4.1)
optdepends=('keylightd: for local socket connection')
provides=(keylightd-tray)
conflicts=(keylightd-tray)

source_aarch64=(keylightd-tray-bin-0.2.3-aarch64-keylightd-tray_0.2.3_linux_arm64.tar.gz::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd-tray_0.2.3_linux_arm64.tar.gz keylightd-tray-bin-0.2.3-aarch64.spdx.json::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd-tray_0.2.3_linux_arm64_sbom.spdx.json)
sha256sums_aarch64=(86a120d14b40bd71d4fa4aa401ffea2ec36d57d242a5fa5b795b4c80f432a290 72f7c2d4fa04e5f028e2d35d0069ef593520850fc08e6a70bb3993d0ca558e02)

source_x86_64=(keylightd-tray-bin-0.2.3-x86_64-keylightd-tray_0.2.3_linux_amd64.tar.gz::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd-tray_0.2.3_linux_amd64.tar.gz keylightd-tray-bin-0.2.3-x86_64.spdx.json::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd-tray_0.2.3_linux_amd64_sbom.spdx.json)
sha256sums_x86_64=(76da05bf2e717e5d89e0ee738296279c42c89ec70c50f8430e086c55311377ab 2a5148da0a7f80bfbe098fa173eb7c45809b099913ceacff0dc1d361e93e3387)

package() {
  install -Dm755 "$srcdir/keylightd-tray" "$pkgdir/usr/bin/keylightd-tray"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/keylightd-tray-bin/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/keylightd-tray-bin/README.md"
  install -Dm644 "$srcdir/keylightd-tray-bin-0.2.3-${CARCH}.spdx.json" "$pkgdir/usr/share/doc/keylightd-tray-bin/sbom.spdx.json"
}
