# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=lucent-bin
_pkgname=lucent
pkgver=2.2.1
pkgrel=1
pkgdesc="Wayland notification daemon and volume/brightness OSD that exits when idle: no memory, no wakeups until it's needed (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/Lucent"
license=('MIT')
depends=('cairo' 'pango' 'glib2' 'dbus' 'libgcc' 'glibc')
optdepends=('wireplumber: lucent osd volume and mic'
            'brightnessctl: lucent osd brightness')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
# Upstream already strips the binary: ship it byte-for-byte, with no empty
# debug package.
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-aarch64.tar.gz")
sha256sums_x86_64=('0cc69371a17b57024c66241e4381193e8d94b503a3f6479f873d4d24a5e00ba8')
sha256sums_aarch64=('d010f44f195d26443eb4c3fa360c1fbcfbda2b01ef11687548e53d48761418f8')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}"

  install -Dm755 lucent "${pkgdir}/usr/bin/lucent"
  install -Dm644 dev.cptdawn.Lucent.service \
    "${pkgdir}/usr/share/dbus-1/services/dev.cptdawn.Lucent.service"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 config.toml "${pkgdir}/usr/share/doc/${_pkgname}/config.toml"
}
