# Maintainer: canersin <139127503+canersin@users.noreply.github.com>
pkgname=unhush-git
pkgver=0.1.4
pkgrel=1
pkgdesc='Opens sites blocked by DPI with one button; finds the zapret2 method that works (latest source)'
arch=(x86_64 aarch64)
url='https://github.com/canersin/unhush'
license=(GPL-3.0-only)
depends=(
    glibc
    hicolor-icon-theme
    libgcc
    nftables
    zapret2 # engine and its Lua files, from /opt/zapret2
    # the desktop app loads these while running
    libglvnd
    libx11
    libxcursor
    libxi
    libxkbcommon
    libxkbcommon-x11
    wayland
)
makedepends=(cargo git)
optdepends=(
    'polkit: set up the service from the app'
    'xdg-utils: open the problem report page from the terminal'
)
provides=(unhush)
conflicts=(unhush)
backup=(etc/xdg/autostart/unhush-tray.desktop)
install=unhush.install
options=(!debug !lto) # ring does not link with makepkg's LTO flags
source=("unhush::git+$url.git")
sha256sums=(SKIP) # git

pkgver() {
    cd unhush
    printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd unhush
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd unhush
    export CARGO_TARGET_DIR=target
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/cargo"
    cargo build --frozen --release -p unhush -p unhush-service -p unhush-app
}

check() {
    cd unhush
    export CARGO_TARGET_DIR=target
    cargo test --frozen -p unhush-core -p unhush-service
}

package() {
    cd unhush
    local lib="$pkgdir/usr/lib/unhush"
    install -Dm755 target/release/unhush{,-service,-app} -t "$lib/"
    install -d "$pkgdir/usr/bin"
    ln -s /usr/lib/unhush/unhush{,-app} "$pkgdir/usr/bin/"

    # The engine comes from the zapret2 package
    install -d "$lib/engine/lua"
    ln -s /opt/zapret2/nfq2/nfqws2 "$lib/engine/nfqws2"
    ln -s /opt/zapret2/lua/zapret-{lib,antidpi}.lua "$lib/engine/lua/"
    install -Dm644 service/lua/zapret-gui.lua -t "$lib/engine/lua/"

    install -Dm644 packaging/linux/unhush.service -t "$pkgdir/usr/lib/systemd/system/"
    install -Dm644 packaging/linux/unhush.desktop -t "$pkgdir/usr/share/applications/"
    # Tray icon at login; it does not start the service
    install -d "$pkgdir/etc/xdg/autostart"
    sed 's/^Exec=.*/& --login/; $a NoDisplay=true' packaging/linux/unhush.desktop > "$pkgdir/etc/xdg/autostart/unhush-tray.desktop"
    install -Dm644 desktop/assets/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/unhush.png"
    install -Dm644 desktop/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/unhush.svg"
    install -Dm644 LICENSE THIRD-PARTY.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
