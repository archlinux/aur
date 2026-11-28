# Contributor: Bruno Pagani <archange@archlinux.org>
# Contributor: Eli Schwartz <eschwartz@archlinux.org>
# Contributor: Alexandre Filgueira <alexfilgueira@antergos.com>

_pkgbase=nemo-extensions
pkgname=nemo-seahorse
pkgver=6.8.1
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
b2sums=('156be3654102b168b70b40e5e6d75425b1976131fd4339251aa955e6c7238d4f50678f2a195088293caab80ce1f2e02e009d1a7cc95d07c818fbc5fc7961bbc5')

build() {
  cd $_pkgbase/$pkgname
  arch-meson . build \
    --libexecdir=lib/$_dir
}

package(){
  cd $_pkgbase/$pkgname
  meson install -C build --destdir="$pkgdir"
}
