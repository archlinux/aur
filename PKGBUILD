# Maintainer: Forest Ames <fox dot ames at smallfox dot io>
_name=RomP
pkgname=romp
pkgver=0.24.0
pkgrel=1
pkgdesc="Natively run your RomM library games"
arch=('x86_64' 'aarch64')
url="https://github.com/RompEmu/RomP"
license=('GPL-3.0-only')
depends=('fontconfig' 'glibc' 'libgcc' 'libstdc++' 'libglvnd' 'libpulse' 'hicolor-icon-theme' 'speexdsp')
makedepends=('cargo')
options=(!lto !buildflags)
source=("$pkgname-$pkgver.tar.gz::https://github.com/RompEmu/RomP/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7e93fafb87f04c39364e32577e5be7a7223ac80c7da8ee230bf9ec64e47378d3')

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
