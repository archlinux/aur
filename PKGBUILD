# Maintainer: futpib-bot <futpib-bot@users.noreply.github.com>

pkgname=iroh-view-git
pkgver=r12.33157a7
pkgrel=1
pkgdesc='Stream X11 windows, applications and displays over Iroh with SSH authentication'
arch=('x86_64')
url='https://github.com/futpib/iroh-view'
license=('GPL-3.0-only')
# X11 and EGL/GLX libraries are also loaded dynamically by the Rust bindings.
depends=(
    'ca-certificates'
    'ffmpeg'
    'libavcodec.so'
    'libavdevice.so'
    'libavfilter.so'
    'libavutil.so'
    'libswscale.so'
    'glibc'
    'libgcc'
    'libglvnd'
    'libpulse'
    'libx11'
    'libxcomposite'
    'libxext'
    'libxrandr'
    'libxtst'
)
makedepends=('cargo' 'clang' 'cmake' 'git')
optdepends=(
    'openssh: authenticate remote sessions'
    'iroh-ssh: authenticate through an Iroh SSH proxy'
    'pulse-native-provider: desktop audio capture and playback'
)
provides=('iroh-view')
conflicts=('iroh-view')
source=("iroh-view::git+$url.git#branch=master")
sha256sums=('SKIP')

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

pkgver() {
    cd "$srcdir/iroh-view" || return
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/iroh-view" || return
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "$srcdir/iroh-view" || return
    CFLAGS+=' -ffat-lto-objects'
    CXXFLAGS+=' -ffat-lto-objects'
    cargo build --frozen --release --bin iroh-view
}

check() {
    cd "$srcdir/iroh-view" || return
    # Fast, self-contained core unit-test allowlist (no Xvfb/KWin/sshd/uinput/encoder deps).
    cargo test --frozen --release --bin iroh-view -- \
        protocol:: config:: connection:: hotkeys::
}

package() {
    cd "$srcdir/iroh-view" || return
    install -Dm755 target/release/iroh-view "$pkgdir/usr/bin/iroh-view"
    install -Dm644 -t "$pkgdir/usr/share/doc/iroh-view" \
        README.md performance.md validation.md
}
