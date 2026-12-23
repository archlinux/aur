# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=melon-bin
_pkgname=melon
pkgver=1.0.18
_chromium=159.0.8154.108
pkgrel=1
pkgdesc="Chromium-based browser where every project gets its own space, with built-in coding agents"
arch=('x86_64')
url="https://melon.surf"
license=('Apache-2.0' 'BSD-3-Clause')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'hicolor-icon-theme' 'libcups' 'libdrm' 'libgcc'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr'
         'libstdc++' 'libxtst' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'ttf-liberation')
optdepends=('libsecret: keep the secrets key in the desktop keyring'
            'xdg-utils: open downloads and links in other applications'
            'qt5-base: Qt 5 theme integration'
            'qt6-base: Qt 6 theme integration')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::https://updates.melon.surf/repo/apt/pool/main/m/melon/melon_${_chromium}-${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}-x86_64.deb")
sha256sums_x86_64=('09912ecd022fe8e9bca40c69d30e83bed55d2bfa0571752e360c81e77b72d3ec')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
  # pacman updates the program; without a feed the built-in updater stays off.
  rm -f "${pkgdir}/opt/melon/update.json"
  # The AppArmor profile only matters where unprivileged user namespaces are restricted.
  rm -rf "${pkgdir}/etc"
  find "${pkgdir}" -type d -exec chmod 755 {} +
  install -Dm644 "${pkgdir}/opt/melon/core/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/opt/melon/core/NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
