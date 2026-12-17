# Maintainer: Sergius <sergius AT sarbs DOT xyz>
pkgname=sarbs-dmenu-git
pkgver=2026.02.26.r66.g52c34e5
pkgrel=1
pkgdesc="Sergi's Dynamic Menu (Teil von SARBS)"
arch=('x86_64')
url="https://codeberg.org/Sergius/dmenu"
license=('MIT')
depends=('libx11' 'libxft' 'libxinerama' 'fontconfig' 'libxrender')
makedepends=('git')
provides=('dmenu')
conflicts=('dmenu')
source=("git+https://codeberg.org/Sergius/dmenu.git")
sha256sums=('SKIP')
options=(!debug)

pkgver() {
  cd "dmenu"
  printf "%s.r%s.g%s" "$(git log -1 --format=%cd --date=format:'%Y.%m.%d')" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "dmenu"
  # CFLAGS/LDFLAGS aus makepkg respektieren
  sed -i 's/^CPPFLAGS =/CPPFLAGS +=/' config.mk
  sed -i 's/^CFLAGS   =/CFLAGS   +=/' config.mk
  sed -i 's/^LDFLAGS  =/LDFLAGS  +=/' config.mk
}

build() {
  cd "dmenu"
  make X11INC=/usr/include/X11 X11LIB=/usr/lib dmenu
}

package() {
  cd "dmenu"

  # Binaries und Skripte
  install -Dm755 dmenu "${pkgdir}/usr/bin/dmenu"
  install -Dm755 dmenu_run "${pkgdir}/usr/bin/dmenu_run"
  install -Dm755 dmenu_path "${pkgdir}/usr/bin/dmenu_path"

  # Manpage
  install -Dm644 dmenu.1 "${pkgdir}/usr/share/man/man1/dmenu.1"
  sed -i "s/VERSION/${pkgver}/g" "${pkgdir}/usr/share/man/man1/dmenu.1"

  # Lizenz
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
