# Maintainer: RiverOnVenus <aur@zhui.dev>
pkgname=shisa
pkgver=0.1.16
pkgrel=1
pkgdesc='App lock for KDE Plasma 6 on Wayland: hides private windows and gates launches via fanotify'
arch=('x86_64')
url='https://github.com/RiverOnVenus/Shisa'
license=('GPL-3.0-or-later')
depends=(
    'polkit'
    'dbus'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'wayland'
    'fontconfig'
    'vulkan-icd-loader'
    'vulkan-driver'
    'hicolor-icon-theme'
)
makedepends=('cargo')
checkdepends=('nodejs')
optdepends=(
    'noto-fonts-cjk: Chinese UI font'
    'kconfig: hide the notifications of locked apps (kwriteconfig6)'
)
install=shisa.install
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('8573f45cb7acde122e130d544853779080d584675e37d74dbf684162c823155e')
# wayland-backend's C log shim fails to link from GCC LTO objects under rust-lld.
options=('!lto')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    # Keep build paths out of the binaries so the package does not mention
    # the build directory.
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/build/shisa --remap-path-prefix=$HOME/.cargo=/build/cargo"
    cargo build --release --frozen
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --workspace --release --frozen
    cargo test -p shisa-agent --test kwin_virtual --release --frozen -- --ignored --show-output
    node --test crates/shisa-agent/tests/*.test.mjs
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 target/release/shisad "$pkgdir/usr/bin/shisad"
    install -Dm755 target/release/shisa-folders "$pkgdir/usr/bin/shisa-folders"
    install -Dm755 target/release/shisa "$pkgdir/usr/bin/shisa"
    install -Dm755 target/release/shisa-agent "$pkgdir/usr/bin/shisa-agent"
    install -Dm755 target/release/shisa-settings "$pkgdir/usr/bin/shisa-settings"

    install -Dm644 data/shisad.service "$pkgdir/usr/lib/systemd/system/shisad.service"
    install -Dm644 data/shisa-folders.service "$pkgdir/usr/lib/systemd/system/shisa-folders.service"
    install -Dm644 data/shisa-folder.servicemenu \
        "$pkgdir/usr/share/kio/servicemenus/shisa-folder.desktop"
    install -Dm644 data/shisa-agent.service "$pkgdir/usr/lib/systemd/user/shisa-agent.service"

    install -Dm644 data/io.github.RiverOnVenus.Shisa.policy \
        "$pkgdir/usr/share/polkit-1/actions/io.github.RiverOnVenus.Shisa.policy"
    install -Dm644 data/49-shisa-admin.rules \
        "$pkgdir/usr/share/polkit-1/rules.d/49-shisa-admin.rules"
    install -Dm644 data/shisa-lock.sysusers \
        "$pkgdir/usr/lib/sysusers.d/shisa-lock.conf"
    install -Dm644 data/io.github.RiverOnVenus.Shisa.conf \
        "$pkgdir/usr/share/dbus-1/system.d/io.github.RiverOnVenus.Shisa.conf"
    install -Dm644 data/shisa-remark.hook "$pkgdir/usr/share/libalpm/hooks/90-shisa-remark.hook"
    install -Dm644 data/io.github.RiverOnVenus.Shisa.desktop \
        "$pkgdir/usr/share/applications/io.github.RiverOnVenus.Shisa.desktop"
    install -d "$pkgdir/usr/share/kglobalaccel"
    ln -s /usr/share/applications/io.github.RiverOnVenus.Shisa.desktop \
        "$pkgdir/usr/share/kglobalaccel/io.github.RiverOnVenus.Shisa.desktop"

    install -Dm644 data/icons/shisa.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.RiverOnVenus.Shisa.svg"
    install -Dm644 data/icons/shisa.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.RiverOnVenus.Shisa-launcher.svg"
    for size in 16x16 22x22; do
        install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/$size/status" data/icons/"$size"/*.svg
    done
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/status" data/icons/22x22/*.svg

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
