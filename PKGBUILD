# Maintainer: Nasir A. <NasirA1991@users.noreply.github.com>
# Template consumed by .github/workflows/release.yml; 2.3.0 and a091a702f6cd2ea3b4f1af283f99eb9649ce5f206b62f863fd125aacc25d367b
# are filled in only for the generated AUR package.
pkgname=gsp370-tray
pkgver=2.3.0
pkgrel=1
pkgdesc='Tray and Plasma widget for the Sennheiser/EPOS GSP 370 (battery and sidetone)'
arch=('x86_64' 'aarch64')
url='https://github.com/NasirA1991/gsp370-tray'
license=('MIT')
depends=('dbus' 'gcc-libs' 'glibc')
makedepends=('rust')
optdepends=('libnotify: low-battery notifications'
            'plasma-workspace: KDE Plasma panel widget')
options=('!debug')
install=gsp370-tray.install
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('a091a702f6cd2ea3b4f1af283f99eb9649ce5f206b62f863fd125aacc25d367b')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/build"
    cargo build --release --locked --manifest-path rust/Cargo.toml
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/build"
    cargo test --release --locked --manifest-path rust/Cargo.toml
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm755 rust/target/release/gsp370-tray "$pkgdir/usr/bin/gsp370-tray"
    install -Dm644 packaging/gsp370-tray.desktop \
        "$pkgdir/usr/share/applications/gsp370-tray.desktop"
    install -Dm644 packaging/gsp370-tray.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/gsp370-tray.svg"
    install -Dm644 packaging/70-gsp370.rules \
        "$pkgdir/usr/lib/udev/rules.d/70-gsp370.rules"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 rust/assets/NotoSans-OFL.txt \
        "$pkgdir/usr/share/licenses/$pkgname/NotoSans-OFL.txt"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 CONTRIBUTING.md "$pkgdir/usr/share/doc/$pkgname/CONTRIBUTING.md"
    install -Dm644 SECURITY.md "$pkgdir/usr/share/doc/$pkgname/SECURITY.md"
    install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    for doc in docs/*.md; do
        install -Dm644 "$doc" "$pkgdir/usr/share/doc/$pkgname/docs/${doc##*/}"
    done
    install -Dm644 docs/tray-icon.png "$pkgdir/usr/share/doc/$pkgname/docs/tray-icon.png"
    for shot in docs/screenshots/*.png; do
        [[ -e "$shot" ]] || continue
        install -Dm644 "$shot" \
            "$pkgdir/usr/share/doc/$pkgname/docs/screenshots/${shot##*/}"
    done
    install -d "$pkgdir/usr/share/plasma/plasmoids/org.nasir.gsp370battery"
    cp -a packaging/plasmoid/gsp370battery/. \
        "$pkgdir/usr/share/plasma/plasmoids/org.nasir.gsp370battery/"
}
