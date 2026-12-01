# Maintainer: Forest Ames <fox dot ames at smallfox dot io>
_name=RomP
pkgname=romp
pkgver=0.23.1
pkgrel=1
pkgdesc="Natively run your RomM library games"
arch=('x86_64' 'aarch64')
url="https://github.com/RompEmu/RomP"
license=('GPL-3.0-only')
depends=('fontconfig' 'glibc' 'libgcc' 'libstdc++' 'libglvnd' 'libpulse' 'hicolor-icon-theme' 'speexdsp')
makedepends=('cargo')
options=(!lto !buildflags)
source=("$pkgname-$pkgver.tar.gz::https://github.com/RompEmu/RomP/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('885f951e382d55db2c2b91a1f4f200c58526cacb57dc0797493e68b96db09666')

prepare() {
	cd "$_name-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
	cd "$_name-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
	cd "$_name-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
	cd "$_name-$pkgver"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname-runner"
	install -Dm0644 -t "$pkgdir/usr/share/applications" "packaging/linux/romp.desktop"
	install -Dm0644 -t "$pkgdir/usr/share/icons/hicolor/256x256/apps" "packaging/linux/romp.png"
}
