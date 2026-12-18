# Maintainer: Alper Ortac <alportac@gmail.com>
pkgname=cozy-studio-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Local-first image studio for generating, reviewing and organizing AI images through your agents (prebuilt)'
arch=('x86_64')
url='https://github.com/gvastethecreator/cozy-studio'
license=('MIT')
depends=('bash' 'glibc' 'libgcc' 'libstdc++' 'xdg-utils' 'hicolor-icon-theme')
optdepends=('codex: Codex image generation provider')
provides=("cozy-studio=$pkgver")
conflicts=('cozy-studio')
options=('!strip' '!debug')
source=("cozy-studio-${pkgver}-linux-x64.zip::$url/releases/download/v${pkgver}/Cozy-Studio-linux-x64.zip"
        'cozy-studio.sh'
        'cozy-studio.desktop')
sha256sums=('632cca0008454bd733d0e1cad048eb49e578ae82cd1a271e4a5ddf02430906bb'
            'b6ac54f0f4525908e25d581c446a7a08c0e45fca6f30e5137681ba39faa9f437'
            '0ac412b53ff701be94eb28bfd1e88c255a73ef74eba2eb5a7e30177e6ed9e3a7')

package() {
  local app="$srcdir/Cozy Studio/app"
  install -d "$pkgdir/opt"
  cp -a "$app" "$pkgdir/opt/cozy-studio"
  # The portable updater and per-install settings do not apply to a pacman install.
  rm -f "$pkgdir/opt/cozy-studio/.env.local"
  chmod 755 "$pkgdir/opt/cozy-studio/runtime/bun"
  install -Dm755 "$srcdir/cozy-studio.sh" "$pkgdir/usr/bin/cozy-studio"
  install -Dm644 "$srcdir/cozy-studio.desktop" \
    "$pkgdir/usr/share/applications/cozy-studio.desktop"
  install -Dm644 "$app/assets/logo.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/cozy-studio.svg"
  install -Dm644 "$app/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$app/THIRD_PARTY_LICENSES.md" \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.md"
  install -Dm644 "$app/runtime/BUN-LICENSE.md" \
    "$pkgdir/usr/share/licenses/$pkgname/BUN-LICENSE.md"
}
