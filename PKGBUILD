# Contributor: Bruno Pagani <archange@archlinux.org>
# Contributor: Eli Schwartz <eschwartz@archlinux.org>
# Contributor: Alexandre Filgueira <alexfilgueira@antergos.com>

_pkgbase=nemo-extensions
pkgname=nemo-seahorse
pkgver=6.8.2
pkgrel=1
pkgdesc='PGP encryption and signing extension for Nemo'
arch=(x86_64)
url='https://github.com/linuxmint/nemo-extensions'
license=(GPL-2.0-or-later)
depends=(
  dbus-glib
  dconf
  gcr
  glib2
  glibc
  gpgme
  gtk3
  libcryptui
  libnotify
  nemo
)
makedepends=(
  git
  glib2-devel
  meson
)
optdepends=('cinnamon-translations: i18n')
source=("git+https://github.com/linuxmint/nemo-extensions.git#tag=$pkgver")
b2sums=('2a56323d108b080d4b46d5f8c5ca585663c1976296b44328553bd0890dd8c2e6a02f2158232ce191a7a0ce15d09121ab51775fee98fbd2286f488eeb2999fc96')

build() {
  cd $_pkgbase/$pkgname
  arch-meson . build \
    --libexecdir=lib/$_dir
}

package(){
  cd $_pkgbase/$pkgname
  meson install -C build --destdir="$pkgdir"
}
