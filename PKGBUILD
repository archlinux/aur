# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=lucent-bin
_pkgname=lucent
pkgver=2.2.0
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
sha256sums_x86_64=('dce48976014589f4ea4a36f63c40ca328fa00b546a1bb89ab5fe4f22d5cb3e92')
sha256sums_aarch64=('956a47bb28e47665e6ce939ca2dba7d939fae7058bb8154d5a14d55db46d2594')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}"

  install -Dm755 lucent "${pkgdir}/usr/bin/lucent"
  install -Dm644 dev.cptdawn.Lucent.service \
    "${pkgdir}/usr/share/dbus-1/services/dev.cptdawn.Lucent.service"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 config.toml "${pkgdir}/usr/share/doc/${_pkgname}/config.toml"
}
