# Maintainer: leychan <leychan@users.noreply.github.com>
pkgname=agent-loom-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Manage rules, Skills, and MCP servers for AI coding agents'
arch=('x86_64')
url=https://github.com/leychan/agent-loom
license=('LicenseRef-Unspecified')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'hicolor-icon-theme')
provides=('agent-loom')
conflicts=('agent-loom')
options=('!strip' '!debug')
_archive="agent-loom-${pkgver}-linux-x86_64-arch"
source=("${url}/releases/download/v${pkgver}/${_archive}.tar.gz")
sha256sums=('05cccb0a5aef30e4aac5bb0e10b3fd6ea3358f29463340520997d646b08a7afc')

package() {
  cd "$srcdir/$_archive"
  install -Dm755 agent-loom "$pkgdir/usr/bin/agent-loom"
  install -Dm644 agent-loom.desktop "$pkgdir/usr/share/applications/agent-loom.desktop"
  local size
  for size in 32 64 128; do
    install -Dm644 "icons/${size}x${size}.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/agent-loom.png"
  done
  install -Dm644 icons/128x128@2x.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/agent-loom.png"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
