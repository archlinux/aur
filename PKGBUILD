# Maintainer: Xitee <59659167+Xitee1@users.noreply.github.com>

pkgname=mic-ducker-git
pkgver=r3.4a1d464
pkgrel=1
pkgdesc='Lower music automatically while a program records from a microphone'
arch=('any')
url='https://github.com/Xitee1/mic-ducker'
license=('GPL-3.0-or-later')
depends=('python' 'pipewire' 'pipewire-pulse' 'libpulse')
makedepends=('git')
provides=('mic-ducker')
conflicts=('mic-ducker')
source=('git+https://github.com/Xitee1/mic-ducker.git')
sha256sums=('SKIP')

pkgver() {
  cd mic-ducker
  ( set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

package() {
  cd mic-ducker
  install -Dm755 mic-ducker "$pkgdir/usr/bin/mic-ducker"
  install -Dm644 mic-ducker.service "$pkgdir/usr/lib/systemd/user/mic-ducker.service"
}
