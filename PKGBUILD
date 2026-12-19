# Maintainer: sphekes <sphekes@qq.com>

pkgname=token-monitor-appimage
pkgver=0.109.0
pkgrel=1
pkgdesc='Real-time token, cost, and AI limits widget for AI coding tools (AppImage)'
arch=('x86_64')
url='https://github.com/Javis603/token-monitor'
license=('MIT')
depends=(
  'alsa-lib' 'at-spi2-core' 'bash' 'cairo' 'dbus' 'expat' 'fuse2' 'glib2'
  'glibc' 'gtk3' 'hicolor-icon-theme' 'libcups' 'libgcc' 'libstdc++' 'libx11'
  'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
  'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'util-linux'
)
checkdepends=('desktop-file-utils')
optdepends=('libsecret: desktop keyring support'
            'xdg-utils: opening external URLs and files')
provides=("token-monitor=${pkgver}")
conflicts=('token-monitor' 'token-monitor-bin' 'token-monitor-git')
options=('!strip' '!debug')

_appimage=Token-Monitor-${pkgver}.AppImage
_license=token-monitor-${pkgver}-LICENSE
_icon=usr/share/icons/hicolor/1024x1024/apps/token-monitor.png
source=(
  'token-monitor'
  "${url}/releases/download/v${pkgver}/${_appimage}"
  "${_license}::https://raw.githubusercontent.com/Javis603/token-monitor/v${pkgver}/LICENSE"
)
noextract=("${_appimage}")
sha256sums=('ed94e79b7cd11f37c009a7725088f9c6fdbad7b1386e52965707befbd619aabf'
            '5bf955bf29afe396b60df8ce4e64b6b7fbb96344744bbebec73cbda206c1401f'
            '250136de456c31d659e54c1804c43a27dadad175336b67226e9509d6310f923c')

prepare() {
  chmod +x "${_appimage}"
  "./${_appimage}" --appimage-extract token-monitor.desktop >/dev/null
  "./${_appimage}" --appimage-extract "${_icon}" >/dev/null
  "./${_appimage}" --appimage-extract 'LICENSE*' >/dev/null

  sed -e 's/^Exec=.*/Exec=token-monitor %U/' \
      -e '/^X-AppImage-Version=/d' \
      squashfs-root/token-monitor.desktop > token-monitor.desktop
}

check() {
  desktop-file-validate token-monitor.desktop
}

package() {
  install -Dm755 "${_appimage}" "${pkgdir}/opt/${pkgname}/token-monitor.AppImage"
  install -Dm755 token-monitor "${pkgdir}/usr/bin/token-monitor"
  install -Dm644 token-monitor.desktop "${pkgdir}/usr/share/applications/token-monitor.desktop"
  install -Dm644 "squashfs-root/${_icon}" "${pkgdir}/${_icon}"

  install -Dm644 "${_license}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -m644 squashfs-root/LICENSE.electron.txt squashfs-root/LICENSES.chromium.html \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}
