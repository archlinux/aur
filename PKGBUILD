# Maintainer: James Churchill <pelrun@gmail.com>
# Contributor: Steven Nyman <https://github.com/stevennyman/webbt>

pkgname=webbt-server-bin
pkgver=0.6.0
pkgrel=1
pkgdesc='Native Web Bluetooth (BLE) support for Firefox and other Gecko-based browsers'
arch=('x86_64' 'aarch64')
url='https://github.com/stevennyman/webbt'
license=(MIT)
options=('!strip' '!debug')
depends=('bluez' 'gcc-libs' 'glibc')
optdepends=('firefox-extension-webbt: Firefox extension that uses this host (also on AMO)'
            'firefox: Firefox browser using the WebBT extension'
            'librewolf: Gecko-based browser alternative'
            'thunderbird: Gecko-based mail client')
# Prebuilt binaries for x86_64/aarch64/i686, repackaged per architecture.
# Upstream release tag is the bare version (no 'v' prefix).
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/stevennyman/webbt/releases/download/${pkgver}/WebBT-Server-for-Firefox-${pkgver}-linux.tar.gz")
sha256sums=('27ff02744b7325c6c72b0c3f50ae075481849456b7ddf4ba32cdba97b13c7387')

package() {
  # Pick the prebuilt binary matching the build architecture
  local _blearch
  case "$CARCH" in
    x86_64)  _blearch=x86_64 ;;
    aarch64) _blearch=aarch64 ;;
    i686)    _blearch=i686 ;;
    *) return 1 ;;
  esac

  # Host binary
  install -Dm755 "${srcdir}/webbt-server/bin/BLEServer-${_blearch}" \
    "${pkgdir}/usr/lib/${pkgname}/BLEServer"

  # Firefox native messaging manifest (system-wide location on Arch)
  install -d "${pkgdir}/usr/lib/mozilla/native-messaging-hosts"
  cat > "${pkgdir}/usr/lib/mozilla/native-messaging-hosts/webbt.server.json" <<EOF
{
  "name": "webbt.server",
  "description": "Web Bluetooth Extension Server",
  "path": "/usr/lib/${pkgname}/BLEServer",
  "type": "stdio",
  "allowed_extensions": [
    "webbt@ff"
  ]
}
EOF

  # Docs and license
  install -Dm644 "${srcdir}/webbt-server/README.txt" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.txt"
  install -Dm644 "${srcdir}/webbt-server/LICENSE.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}

