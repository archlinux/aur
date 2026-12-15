# Maintainer: hoywu <wu_git [at-symbol] outlook [dot] com>
# Contributor: Spark Xia <legion20220808 [at] gmail [dot] com>

pkgname=longbridge-pro
pkgver=1.3.1
# The stable release manifest includes the build commit in the archive name.
_commit=144cc32
pkgrel=1
pkgdesc="Professional desktop trading platform for global markets"
arch=('x86_64')
url="https://longbridge.com/desktop"
license=('LicenseRef-Longbridge-Proprietary')
depends=(
  'alsa-lib'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libegl'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'webkit2gtk-4.1'
  'xdg-utils'
)
optdepends=(
  'vulkan-driver: Vulkan rendering'
  'xdg-desktop-portal-impl: Native file picker integration'
  'org.freedesktop.secrets: Credential storage'
)
conflicts=('longbridge-bin' 'longbridge-pro-appimage')
options=('strip' '!debug')

# The terms URL is unversioned. Update the cache filename and checksum together.
_license=longbridge-pro-terms-sg-20260309.md
source=(
  "https://assets.lbkrs.com/github/release/longbridge-desktop/stable/longbridge-v${pkgver}-g${_commit}-linux-x86_64.tar.gz"
  "${_license}::https://longbridge.com/sg/en/support/topics/Other/user-agreement.md"
)
sha256sums=('aa6e4b3405d68e59b5b5e80190c6c20884de76c57eb61c3cb594642fed6ead24'
            'fa37c79013e0bff36d55cadb0ce275fa87b9580c32613e8ae0dedb75cd461a72')

prepare() {
  # The Longbridge CLI owns /usr/bin/longbridge.
  sed -i -E \
    -e 's/^Name=Longbridge$/Name=Longbridge Pro/' \
    -e 's/^(TryExec|Exec)=longbridge$/\1=longbridge-desktop/' \
    longbridge.app/share/applications/longbridge-desktop.desktop
}

package() {
  install -Dm755 longbridge.app/bin/longbridge "${pkgdir}/usr/bin/longbridge-desktop"
  install -Dm644 longbridge.app/share/applications/longbridge-desktop.desktop \
    -t "${pkgdir}/usr/share/applications/"

  local icons=longbridge.app/share/icons/hicolor
  install -Dm644 "${icons}/512x512/apps/longbridge.png" \
    -t "${pkgdir}/usr/share/icons/hicolor/512x512/apps/"
  install -Dm644 "${icons}/1024x1024/apps/longbridge.png" \
    -t "${pkgdir}/usr/share/icons/hicolor/512x512@2/apps/"

  install -Dm644 "${_license}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
