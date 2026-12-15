# Maintainer: Sighthesia <sighthesia@qq.com>
pkgname=moltskin-browser-bin
pkgver=1.0.8
pkgrel=1
pkgdesc="Open-source anti-detect fingerprint browser (patched Chromium 159) for isolated multi-account browsing and AI agents"
arch=('x86_64')
url="https://github.com/yushui2022/Moltskin-Browser"
license=('MIT')
provides=('moltskin-browser' 'moltskin')
conflicts=('moltskin-browser' 'moltskin')
# Upstream publishes Linux builds less often than macOS (v1.0.10 is macOS-only
# at packaging time); 1.0.8 is the latest Linux x86_64 release. The tarball is
# self-contained (bundled CPython 3.12 + patched Chromium), so only the system
# libraries Chromium links against are needed (mapped from the upstream .deb
# Depends). User data defaults to $XDG_DATA_HOME/Moltskin (see launcher).
depends=(
  'alsa-lib'
  'at-spi2-atk'
  'at-spi2-core'
  'atk'
  'cairo'
  'dbus'
  'expat'
  'gcc-libs'
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'libcups'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxcrypt-compat'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
)
optdepends=(
  'qt5-base: native Qt5 theme integration for the bundled Chromium'
  'qt6-base: native Qt6 theme integration for the bundled Chromium'
  'libsecret: keyring storage for vault credentials on Linux'
  'xdg-utils: open URLs with the system handler'
  'fonts-noto-cjk: CJK font coverage (upstream recommends)'
)
options=(!strip !debug)
source=(
  "Moltskin-${pkgver}-Linux-x64.tar.gz::https://github.com/yushui2022/Moltskin-Browser/releases/download/v${pkgver}/Moltskin-${pkgver}-Linux-x64.tar.gz"
  "moltskin.desktop"
)
sha256sums=(
  '5dbc3e687fbf00ade9ccc51af8519a9e042e77b07dcb568fbdb90303c95955df'
  '336045df605d1864bde99415fdc05318f38c14ce28922cc21ade73a515bf7a29'
)

package() {
  local _src="${srcdir}/Moltskin-${pkgver}-Linux-x64"

  install -dm755 "${pkgdir}/opt/moltskin"
  cp -a "${_src}/app" "${_src}/browser" "${_src}/python" "${pkgdir}/opt/moltskin/"
  install -Dm755 "${_src}/moltskin" "${pkgdir}/opt/moltskin/moltskin"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/moltskin/moltskin "${pkgdir}/usr/bin/moltskin"

  install -Dm644 "${srcdir}/moltskin.desktop" \
    "${pkgdir}/usr/share/applications/moltskin.desktop"
  install -Dm644 "${_src}/app/web/logo.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/moltskin.png"

  install -Dm644 "${_src}/app/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
