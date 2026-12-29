# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgname=paperling
pkgdesc="A minimal, distraction-free markdown editor"
pkgver=1.6.0
pkgrel=1
arch=(x86_64)
url="https://github.com/Razee4315/Paperling"
license=(Apache-2.0)
depends=(glibc libgcc gtk3 dbus libsoup3 cairo gdk-pixbuf2 webkit2gtk-4.1 hicolor-icon-theme)
makedepends=(bun cargo cargo-tauri nodejs)
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e0e6f1c58391c44eb0e413f7b948e6904341778188dc0c3dfc14a2a2775ea301')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${pkgname^}-$pkgver"
    bun install --frozen-lockfile --ignore-scripts
    cd src-tauri
    cargo update
    cargo fetch --locked --target host-tuple
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export AWS_LC_SYS_NO_JITTER_ENTROPY=1
    cd "${pkgname^}-$pkgver"
    bun run cargo tauri build -b deb --no-sign --ci -- --frozen
}

package() {
    local _arch_x86_64=amd64
    local _arch_aarch64=aarch64
    local _target="_arch_${CARCH}"

    cd "${pkgname^}-$pkgver/src-tauri/target/release/bundle/deb/${pkgname^}_${pkgver}_${!_target}/data"
    cp -a usr "$pkgdir"
    install -Dm644 "$srcdir/${pkgname^}-$pkgver/README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 "$srcdir/${pkgname^}-$pkgver/"{LICENSE,NOTICE} -t "$pkgdir/usr/share/licenses/$pkgname/"
}

