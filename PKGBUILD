pkgname=blitzit
pkgdesc="To-do list and task management app with a built-in timer"
pkgrel=1
pkgver='3.0.54'
arch=(x86_64)
url=https://blitzit.app
source=(
	"https://github.com/blitzit-hq/desktop-release-v3/releases/download/v${pkgver}/Blitzit-3.0-${pkgver}-amd64.deb"
)
makedepends=('binutils' 'tar')
depends=(
  'gtk3'
  'libnotify'
  'nss'
  'libxss'
  'libxtst'
  'xdg-utils'
  'at-spi2-core'
  'util-linux'
  'libsecret'
)
noextract=(
	"Blitzit-3.0-${pkgver}-amd64.deb"
)
sha256sums=('b756ee6e592aba47c40f32e31bfc9a5234f1a10862af7f40049cafd617236a02')

prepare() {
  ar x "Blitzit-3.0-${pkgver}-amd64.deb" data.tar.xz
  tar -xf data.tar.xz -C "$srcdir"
}

package() {
  cd "$srcdir"
  install -dm755 "$pkgdir"
  cp -a opt usr "$pkgdir/"
}
