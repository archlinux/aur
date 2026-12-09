# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=gpuitop-git
_pkgname=gpuitop
pkgver=0.1.0.r80.gf61411c
pkgrel=1
pkgdesc='GPU-accelerated task manager with per-process VRAM tracking, built with GPUI'
arch=('x86_64' 'aarch64')
url='https://github.com/Kyza/gpuitop'
license=('MIT')
depends=(
    'fontconfig'
    'freetype2'
    'gcc-libs'
    'glibc'
    'libx11'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=('cargo' 'cmake' 'git' 'vulkan-headers')
optdepends=(
    'nvidia-utils: per-process VRAM tracking on NVIDIA GPUs (NVML)'
    'rocm-smi-lib: per-process VRAM tracking on AMD GPUs'
    'polkit: relaunch elevated via pkexec'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=(
    "git+$url.git"
    'git+https://github.com/lucide-icons/lucide.git'
)
sha256sums=(
    'SKIP'
    'SKIP'
)

pkgver() {
    cd "$_pkgname"
    local _ver
    _ver=$(sed -n 's/^version = "\(.*\)"/\1/p' crates/gpuitop/Cargo.toml | head -n1)
    printf '%s.r%s.g%s' "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    git submodule init
    git config submodule.icons/lucide.url "$srcdir/lucide"
    git -c protocol.file.allow=always submodule update

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    # build.rs writes gpuitop.desktop into $CARGO_TARGET_DIR/release and
    # unwraps the variable, so it must be set explicitly.
    export CARGO_TARGET_DIR="$PWD/target"
    cargo build --frozen --release --features packaging
}

package() {
    cd "$_pkgname"
    install -Dm755 target/release/$_pkgname -t "$pkgdir/usr/bin/"
    install -Dm644 target/release/$_pkgname.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
