# Maintainer: vxperson <https://github.com/vxperson>
pkgname=cyanctl
pkgver=0.4.30
pkgrel=1
pkgdesc="Installer and manager for the cyan1de Hyprland + Quickshell desktop"
arch=('x86_64')
url="https://github.com/vxperson/cyan1de"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=(
    'sudo: run pacman and systemctl with elevated privileges'
    'systemd: enable required system and user services'
    'xdg-utils: register default MIME applications during install'
)
makedepends=('git' 'rust')
options=(!lto)
source=("git+https://github.com/vxperson/cyan1de.git#tag=v$pkgver")
sha256sums=('6254a15d0db767ac6960b3723f6219eb69b09cea6e7a81cee2bc738075884cfc')

build() {
    cd "$srcdir/cyan1de/cli"
    export CARGO_TARGET_DIR="$srcdir/target"
    cargo build --release --locked
}

check() {
    cd "$srcdir/cyan1de/cli"
    export CARGO_TARGET_DIR="$srcdir/target"
    cargo test --locked
}

package() {
    install -Dm755 "$srcdir/target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 "$srcdir/cyan1de/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/cyan1de/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
