# Maintainer: Oliver Schantz (frequency403)

pkgname=openssh-gui-bin
pkgver=3.10.0 # x-release-please-version
pkgrel=1
pkgdesc="SSH key manager with a GUI: keys, SSH config, known_hosts, authorized_keys and SSH agent (release build)"
arch=('x86_64')
url="https://frequency403.github.io/OpenSSH-GUI/"
license=('MIT')
# The X11 libraries and fontconfig are loaded at run time, so namcap does not find them.
depends=('fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'icu' 'krb5' 'libice' 'libsm' 'libx11' 'libxcursor' 'libxext' 'libxi' 'libxrandr' 'openssl')
optdepends=('openssh: SSH agent')
provides=("openssh-gui=${pkgver}")
conflicts=('openssh-gui')
# The .NET application is attached to the executable. Stripping would remove it.
options=('!strip' '!debug')

_repo="https://github.com/frequency403/OpenSSH-GUI"
_raw="https://raw.githubusercontent.com/frequency403/OpenSSH-GUI/v${pkgver}"
source=(
  "openssh-gui-${pkgver}::${_repo}/releases/download/v${pkgver}/OpenSSH-GUI-linux-x64"
  "openssh-gui-${pkgver}.svg::${_raw}/images/openssh-gui.svg"
  "openssh-gui-${pkgver}.png::${_raw}/packaging/appicon.png"
  "openssh-gui-${pkgver}.desktop::${_raw}/openssh-gui.desktop"
  "LICENSE-${pkgver}::${_raw}/LICENSE"
)
sha256sums=('84b727ffdaa97da25a0392392c533c8aaa4c0ad834e9c47230380e5aba7a93bf'
            '9c0a7832334523908dd6e23578f093093c702bc1fee3c8069d8d379f474596af'
            '19d7c119dcd8aaf1b2bac47325ebf73ac4b32bb3f757e62276a154845be49774'
            '06b2f0e1639a8ea7195b0df09686e1af0d3a3116115aeeb636fce9fb319677d4'
            '04765b5ced4962532281a4c40754d25380df5e89e49bf3f0ea9054f05a6ee34a')

package() {
  install -Dm755 "openssh-gui-${pkgver}" "${pkgdir}/usr/bin/openssh-gui"
  install -Dm644 "openssh-gui-${pkgver}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openssh-gui.svg"
  install -Dm644 "openssh-gui-${pkgver}.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/openssh-gui.png"
  install -Dm644 "openssh-gui-${pkgver}.desktop" "${pkgdir}/usr/share/applications/io.github.frequency403.openssh_gui.desktop"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
