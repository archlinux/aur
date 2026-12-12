pkgname=driftwm-bin
pkgver=0.22.1
pkgrel=1
pkgdesc="Trackpad-first infinite canvas Wayland compositor - Prebuilt binary distribution"
arch=('x86_64')
url="https://github.com/malbiruk/driftwm"
license=('GPL-3.0-or-later')

depends=('libdisplay-info' 'libinput' 'seatd' 'mesa' 'libxkbcommon')

provides=("driftwm=$pkgver")
conflicts=('driftwm')

source=("https://github.com/qofqoflop/driftwm-bin/releases/download/v${pkgver}/driftwm-linux-x86_64.tar.gz")
sha256sums=('b9ba5dfe7035d9bd600782432d92288cbb88fe7bb36dc290bfe9403dd5a8b5cd')

noextract=('driftwm-linux-x86_64.tar.gz')

package() {
    tar -xzf "$srcdir/driftwm-linux-x86_64.tar.gz" \
        -C "$pkgdir"
}
