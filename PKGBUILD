# Maintainer: wanger <310779211wym@gmail.com>
pkgname=mineral
pkgver=0.6.2
pkgrel=1
pkgdesc="A multi-source TUI music player in Rust — ratatui frontend, pluggable channel backends, real streaming playback with lyrics & spectrum."
arch=('x86_64')
url="https://github.com/10knamesmore/Mineral"
license=('AGPL-3.0-or-later')
options=(!lto !debug)
depends=('alsa-lib' 'openssl' 'zlib' 'gcc-libs')
makedepends=('cargo' 'cmake' 'nasm')
# 同版本重打包(hotfix)的 patch 列表。仓库里恒为空,不要手工填:
# aur-publish 工作流按 dispatch 输入的 commit SHA 现场生成 patch 并注入此数组,
# release.yml 正式发版渲染时强制清空(新 tag 已含修复,残留 patch 会二次 apply 失败)。
_patches=()
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz" "${_patches[@]}")
sha256sums=('2c3a48b4fa58c608f00928046d9a83886d2cbef78acabcd1fb4a69886db8cc88')

prepare() {
    cd "Mineral-$pkgver"
    local p
    for p in "${_patches[@]}"; do
        patch -Np1 -i "$srcdir/$p"
    done
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "Mineral-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --package mineral
}

package() {
    cd "Mineral-$pkgver"
    install -Dm755 "target/release/mineral" "$pkgdir/usr/bin/mineral"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
