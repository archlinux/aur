# Maintainer: Gabriel Kaszewski <gabrielkaszewski@gmail.com>
pkgname=k-wallpaper
pkgver=1.0.0
pkgrel=1
pkgdesc="Video wallpapers for Wayland desktops, with a settings window and KDE Plasma integration"
arch=('x86_64')
url="https://git.gabrielkaszewski.dev/GKaszewski/k-wallpaper"
license=('MIT')
depends=(
    'gdk-pixbuf2'
    'glib2'
    'glibc'
    'gst-libav'
    'gst-plugins-bad-libs'
    'gst-plugins-base'
    'gst-plugins-base-libs'
    'gst-plugins-good'
    'gstreamer'
    'gtk4'
    'libadwaita'
    'libgcc'
    'pango'
    'wayland'
)
makedepends=('cargo')
optdepends=(
    'gst-plugin-va: hardware decoding on AMD and Intel GPUs'
    'kwin: pause while windows cover the wallpaper'
    'plasma-workspace: show the video behind desktop icons and widgets'
    'upower: freeze the wallpaper on battery'
)
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('9a9c7ff69d728fe19af502f97598aa3c1467b93b74cfd830a92d2f4b942ee813')

build() {
    cd "$pkgname"
    cargo build --release --locked
}

package() {
    cd "$pkgname"
    local plasma_plugin=dev.gabrielkaszewski.k-wallpaper
    local desktop_file=dev.gabrielkaszewski.KWallpaper.Settings.desktop

    install -Dm755 -t "$pkgdir/usr/bin" target/release/k-wallpaper target/release/k-wallpaper-settings
    install -Dm644 -t "$pkgdir/usr/share/applications" "contrib/$desktop_file"

    install -Dm644 -t "$pkgdir/usr/lib/systemd/user" contrib/k-wallpaper.service
    sed -i 's|%h/.cargo/bin/|/usr/bin/|' "$pkgdir/usr/lib/systemd/user/k-wallpaper.service"

    install -Dm644 -t "$pkgdir/usr/share/plasma/wallpapers/$plasma_plugin" \
        contrib/plasma-wallpaper/metadata.json
    install -Dm644 -t "$pkgdir/usr/share/plasma/wallpapers/$plasma_plugin/contents/ui" \
        contrib/plasma-wallpaper/contents/ui/main.qml

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
