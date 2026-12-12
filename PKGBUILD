# Maintainer: Nathan Burke <dev@bigland.cc>
pkgname=sysmon-tui
_repo=sysmon
pkgver=1.7.0
pkgrel=1
pkgdesc='Live terminal system monitor written in pure C'
arch=('x86_64' 'i686')
url='https://github.com/Lightcode-Dev/sysmon'
license=('GPL-3.0-or-later')
depends=('glibc')
makedepends=('gcc' 'make')
optdepends=('nvidia-utils: GPU panel for NVIDIA cards')
conflicts=('sysmon' 'sysmon-git')
source=("$_repo-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8130a10d31073dc76d77ec4d32e8ba17943774782940dd2290706a364e09f440')

build() {
  cd "$_repo-$pkgver"
  # makepkg exports CFLAGS and LDFLAGS from /etc/makepkg.conf; the Makefile honours them
  make CFLAGS="$CFLAGS" LDFLAGS="$LDFLAGS"
}

package() {
  cd "$_repo-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
}
