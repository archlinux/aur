# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Ryszard Knop <dragoon at dragonic dot eu>

_name=pmrp
pkgname="${_name}-git"
pkgver=r21.a185281
pkgrel=1
pkgdesc="Little Bash script for playing various internet radio stations"
arch=('any')
url="https://github.com/hakerdefo/${_name}"
license=('CC0-1.0')
provides=("${_name}")
conflicts=("${_name}")
depends=('bash' 'mpg123')
makedepends=('git')

source=($pkgname::git+$url.git)
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  ( set -o pipefail
    git describe --long 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  )
}

package() {
  cd "$pkgname"
  install -Dm755 "${_name}" "$pkgdir/usr/bin/${_name}"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

