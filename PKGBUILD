# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: a821
# Contributor: Максим <maxlogaev@proton.me>

_name=kex
pkgname="${_name}-git"
pkgver=r59.14764a6
pkgrel=1
pkgdesc="KolibriOS emulator for running applications in Linux."
url="https://github.com/tsdima/${_name}"
arch=('x86_64')
license=('GPL-3.0-or-later')
provides=("${_name}")
conflicts=("${_name}")
depends=('curl' '7zip' 'bash' 'xz' 'pipewire-pulse' 'libxrender' 'libx11')
makedepends=('git' 'libpulse')
install="$pkgname.install"

source=(
  "git+${url}.git"
  'kex-setup'
)
sha256sums=('SKIP'
            '4631599b738deb6f4c3eea8a2e14dd221d26ac33a0d9ae0b027280c9de46e1a0')

pkgver() {
  cd "${_name}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${_name}"
  gcc -o kex main.c k_*.c \
    -lX11 -lXrender -lrt -llzma \
    -ldl -lpulse-simple -lpulse \
    -lpthread -D_GNU_SOURCE
}

package() {
  install -Dm755 "${_name}/${_name}" kex-setup -t "$pkgdir/usr/bin"
}

