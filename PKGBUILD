# Maintainer: willemw <willemw12@gmail.com>
# Contributor: Tatsunori Aoki <ginjiro.135 at gmail dot com>
# Contributor: David Rosenstrauch <darose@darose.net>

_srcname=todo.txt-cli
pkgname=todotxt
pkgver=2.15.0
pkgrel=2
pkgdesc='Simple and extensible shell script for managing your todo.txt file'
arch=(any)
url=https://github.com/todotxt/todo.txt-cli
license=(GPL-3.0-or-later)
makedepends=(git)
optdepends=('bash-completion: tab completion')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2a827473c46130479395f44c71861e8be5ff1c719944d5062474d7a8d84ba724')

prepare() {
  echo "VERSION=$pkgver" >$_srcname-$pkgver/VERSION-FILE

  # Rename completion file to "todo.sh"
  sed -i 's/\(todo_completion.*todo$\)/\1.sh/' $_srcname-$pkgver/Makefile
}

build() {
  make -C $_srcname-$pkgver
}

check() {
  make -C $_srcname-$pkgver test
}

package() {
  mkdir -p $_srcname-$pkgver/todo.txt_cli-$pkgver # Patch

  make -C $_srcname-$pkgver install \
    INSTALL_DIR="$pkgdir/usr/bin" \
    CONFIG_DIR="$pkgdir/etc" \
    BASH_COMPLETION="$pkgdir/usr/share/bash-completion/completions"
}
