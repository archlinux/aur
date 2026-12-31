# Maintainer: Envoy5371 <aur.underpass328 at simplelogin dot com>
pkgname=niform
pkgver=0.2.1
pkgrel=1
pkgdesc='Shader-based audio visualizer for Wayland'
arch=('x86_64')
url='https://gitlab.com/khailz04/niform'
license=('MIT')
install=niform.install
depends=('gcc-libs' 'glibc' 'libpulse' 'wayland')
optdepends=(
    'libglvnd: OpenGL rendering backend'
    'vulkan-icd-loader: Vulkan rendering backend'
)
makedepends=('cargo' 'libxkbcommon')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
b2sums=('ae8776734579ce80b492e7c3419e0ec3d5b5bf04caf8ffca6bdfa93fd40e52f755455dea3f6dcd6a5324cb491a0591d4b3b48b627eae6391e4375e0b2f9f9298')

_archive="$pkgname-v$pkgver"

prepare() {
    cd "$_archive"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_archive"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --release --frozen
}

check() {
    cd "$_archive"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$_archive"
    install -Dm0755 target/release/niform         "$pkgdir/usr/bin/niform"
    install -Dm0644 contrib/niform.service        "$pkgdir/usr/lib/systemd/user/niform.service"
    install -Dm0644 LICENSE                       "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm0644 CHANGELOG.md                  "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    install -Dm0644 shaders/*.wgsl -t             "$pkgdir/usr/share/niform/shaders/"
}
