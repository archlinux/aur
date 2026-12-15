# Maintainer: hoywu <wu_git [at-symbol] outlook [dot] com>

pkgname=github-copilot-app-appimage
pkgver=1.8.0
pkgrel=1
pkgdesc="Desktop client for running coding agents across GitHub repositories"
arch=('x86_64')
url="https://github.com/github/app"
license=('LicenseRef-GitHub-Copilot-Proprietary')
# The AppImage bundles GTK and WebKit, but still links to these host libraries.
depends=(
  'alsa-lib'
  'bash'
  'desktop-file-utils'
  'e2fsprogs'
  'expat'
  'fontconfig'
  'freetype2'
  'fribidi'
  'fuse3'
  'git'
  'glibc'
  'gmp'
  'harfbuzz'
  'hicolor-icon-theme'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libgpg-error'
  'libstdc++'
  'libx11'
  'libxcb'
  'mesa'
  'wayland'
  'xdg-utils'
  'zlib'
)
makedepends=('7zip')
optdepends=(
  'jack: JACK audio support'
  'libpulse: PulseAudio support'
  'org.freedesktop.secrets: Credential storage'
)
provides=("github-copilot-app=${pkgver}")
conflicts=('github-copilot-app')
# Stripping the AppImage runtime would discard its appended SquashFS image.
options=('!strip' '!debug')

_appimage="${pkgname}-${pkgver}.AppImage"
_license="github-copilot-app-${pkgver}-License.md"
source=(
  "${_appimage}::${url}/releases/download/v${pkgver}/GitHub-Copilot-linux-x64.AppImage"
  "${_license}::https://raw.githubusercontent.com/github/app/v${pkgver}/License.md"
  'github.sh'
  'update-desktop-database.sh'
)
noextract=("${_appimage}")
sha256sums=('7099fc0e2048cabd6420c84ed31ed8e5c76ca85b5a0f09ceebc0b8a0ee64ea20'
            'eabc2f07ec11338d4c6bd732b5975798ca98b3dd50abf6c520f2dc54215bc7d7'
            'c7f19b175e93daeffac72423287046ad40c9f40ca5be04d541749d6b5281da06'
            '3fade6597f8979a1f162226a5945311762b03664977ffa7d70eade900af3c798')

prepare() {
  # Read only the desktop assets without executing or modifying the AppImage.
  7z x -y -bso0 -bsp0 "${_appimage}" \
    'usr/share/applications/GitHub Copilot.desktop' \
    'usr/share/icons/hicolor/*/apps/github.png'
  sed -i \
    -e 's/^Categories=.*/Categories=Development;/' \
    -e "s/^Comment=.*/Comment=${pkgdesc}/" \
    -e 's/^Exec=.*/Exec=github %u/' \
    -e 's/^Icon=.*/Icon=github-copilot/' \
    'usr/share/applications/GitHub Copilot.desktop'
}

package() {
  install -Dm755 "${_appimage}" "${pkgdir}/opt/${pkgname}/${pkgname}.AppImage"
  install -Dm755 github.sh "${pkgdir}/usr/bin/github"
  install -Dm755 update-desktop-database.sh \
    "${pkgdir}/opt/${pkgname}/bin/update-desktop-database"

  install -Dm644 'usr/share/applications/GitHub Copilot.desktop' \
    "${pkgdir}/usr/share/applications/github-copilot.desktop"

  # Upstream's 256x256@2 file is a 256-pixel image.
  local size icons=usr/share/icons/hicolor
  for size in 32x32 128x128 256x256@2; do
    install -Dm644 "${icons}/${size}/apps/github.png" \
      "${pkgdir}/${icons}/${size%@2}/apps/github-copilot.png"
  done
  install -Dm644 "${_license}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
