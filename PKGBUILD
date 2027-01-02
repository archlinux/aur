# SPDX-FileCopyrightText: 2026 Michael Picht <mipi@fsfe.org>
#
# SPDX-License-Identifier: GPL-3.0-or-later

# Maintainer: Michael Picht <mipi@fsfe.org>

_pkgorg=git.nerdstuff.org/mipi
_reponame=nerdic
pkgname=nerdic-greeter
pkgver=0.2.2
pkgrel=1
pkgdesc="Login screen in the look of nerdic, based on greetd and ReGreet"
arch=(
  any
)
url="https://${_pkgorg}/${_reponame}/"
license=(GPL-3.0-or-later)
source=("${pkgname}-${pkgver}.tar.gz::https://${_pkgorg}/${_reponame}/archive/${pkgver}.tar.gz")
sha256sums=('4c52b9b0b3d23a333c928ad70ddc9f90d28be2f10b688cda2e69494ca049049d')
depends=(
  cage
  greetd
  greetd-regreet
  nerdic
  sudo
)
optdepends=(
  'gnome-keyring: unlocking the keyring at login'
)
makedepends=(
  make
)
install=nerdic-greeter.install

build() {
  cd "${_reponame}" || return
  make greeter
}

package() {
  cd "${_reponame}" || return
  make DESTDIR="$pkgdir" install-greeter
}
