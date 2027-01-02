pkgname=greetd-drmgreet-git
pkgver=r175.g5e8f6f687d54
pkgrel=1
pkgdesc='DRM/KMS greeter for greetd'
arch=('x86_64')
url='https://github.com/McbeEringi/drmgreet'
license=('MIT')
depends=('dbus' 'fontconfig' 'glibc' 'greetd' 'libgcc' 'libglvnd' 'libinput' 'libxkbcommon' 'mesa' 'seatd' 'systemd-libs' 'ttf-font' 'xkeyboard-config')
makedepends=('cargo' 'coreutils' 'git' 'pkgconf')
optdepends=('ttf-nerd-fonts-symbols: fallback glyphs for Nerd Fonts icons'
            'upower: battery indicator and charging state')
provides=('drmgreet' 'drmgreet-git')
conflicts=('drmgreet' 'drmgreet-git')
source=("drmgreet::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd drmgreet
    printf 'r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=12 HEAD)"
}

prepare() {
    cd drmgreet
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd drmgreet
    CARGO_NET_OFFLINE=true make build
}

package() {
    cd drmgreet
    CARGO_NET_OFFLINE=true make install PREFIX=/usr DESTDIR="$pkgdir"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
