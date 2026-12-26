# SPDX-FileCopyrightText: 2026 Michael Picht <mipi@fsfe.org>
#
# SPDX-License-Identifier: GPL-3.0-or-later

# Maintainer: Michael Picht <mipi@fsfe.org>

_pkgorg=codeberg.org/mipi
pkgname=alise
pkgver=0.7.1
pkgrel=1
pkgdesc="Declarative Arch Linux installer in Guile Scheme"
arch=(any)
url="https://${_pkgorg}/${pkgname}/"
license=(GPL-3.0-or-later)
source=("${pkgname}-${pkgver}.tar.gz::https://${_pkgorg}/${pkgname}/archive/${pkgver}.tar.gz")
sha256sums=('152d7222935e7d43406f2a52e0033ec262dde3ba7808db02174ed7fafc873e17')
conflicts=(alise-git)
depends=(
  guile
  guile-ssh
)
makedepends=(
  make
)
options=(
  !debug
)

package() {
  cd "${pkgname}" || return
  make DESTDIR="$pkgdir" install
}
