# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
# Contributor: Georg Wagner <puxplaying_at_gmail_dot_com>
pkgname=gnome-shell-extension-oh-my-shell-git
pkgver=1.2.0.r355.g655c02a
pkgrel=1
pkgdesc="Keyboard-driven tiling and stacking for GNOME Shell"
arch=('any')
url="https://github.com/puxplaying/oh-my-shell"
license=('GPL-3.0-or-later')
depends=('gnome-shell')
makedepends=(
  'git'
  'npm'
)
optdepends=(
  'gnome-control-center: keybinding categories'
  'gnome-shell-extensions: for Native Window Placment extension'
)
provides=("${pkgname%-git}" 'gnome-shell-extension-pop-shell')
conflicts=("${pkgname%-git}" 'gnome-shell-extension-pop-shell')
source=('git+https://github.com/puxplaying/oh-my-shell.git')
sha256sums=('SKIP')

pkgver() {
  cd oh-my-shell
  git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd oh-my-shell
  export npm_config_cache="$srcdir/npm_cache"
  npm ci --no-audit --no-fund
}

build() {
  cd oh-my-shell
  export npm_config_cache="$srcdir/npm_cache"
  make
}

package() {
  cd oh-my-shell
  make DESTDIR="$pkgdir" install

  # install the schema file
  install -Dm644 schemas/org.gnome.shell.extensions.pop-shell.gschema.xml -t \
    "$pkgdir/usr/share/glib-2.0/schemas/"

  # install the gnome-control-center keybindings
  install -Dm644 keybindings/*.xml -t \
    "$pkgdir/usr/share/gnome-control-center/keybindings/"

  # install the schema override files
  install -Dm644 "packaging/$pkgname"/*.pop-shell.gschema.override -t \
    "$pkgdir/usr/share/glib-2.0/schemas/"
}
