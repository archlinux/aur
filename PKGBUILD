# Maintainer: txgde-space
pkgname=musicfree-desktop-wayland-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="插件化、定制化、无广告的免费音乐播放器，支持原生 Wayland 和可选的悬浮歌词"
arch=('x86_64')
url='https://github.com/txgde-space/MusicFreeDesktop'
license=('AGPL-3.0-only' 'MIT')
depends=(
    'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
    'hicolor-icon-theme' 'libcups' 'libgcc' 'libstdc++' 'libx11' 'libxcb'
    'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
    'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs'
)
optdepends=(
    'gtk4: 悬浮窗口界面（安装 gtk4-layer-shell 时自动引入）'
    'gtk4-layer-shell: Wayland 悬浮歌词和迷你窗口置顶（需同时安装 python-gobject 和 python-cairo）'
    'python-gobject: 悬浮窗口的 GTK 4 绑定'
    'python-cairo: 悬浮窗口的鼠标穿透支持'
    'fcitx5-rime: 使用 Fcitx5 和 Rime 输入中文'
)
options=('!strip' '!debug')
source=("${url}/releases/download/${pkgver}/MusicFree-Desktop-Linux-Wayland-x64-${pkgver}.tar.gz")
sha256sums=('bda2297c045a2d120bf69f46f712ac8f813b8cec12af1ea350948577dd88e57a')

package() {
    local dest="$pkgdir/usr/lib/musicfree-desktop-wayland"
    cd "MusicFree-wayland-linux-x64-$pkgver"
    install -d "$dest"
    cp -a --no-preserve=ownership . "$dest/"
    chmod 4755 "$dest/chrome-sandbox"

    install -Dm644 LICENSE.MusicFree -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.Electron"
    install -Dm644 resources/res/logo.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/musicfree-wayland.png"

    install -d "$pkgdir/usr/bin"
    ln -s ../lib/musicfree-desktop-wayland/MusicFree "$pkgdir/usr/bin/musicfree-wayland"

    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/musicfree-wayland.desktop" <<'EOF'
[Desktop Entry]
Name=MusicFree Wayland
GenericName=Music Player
GenericName[zh_CN]=音乐播放器
GenericName[zh_TW]=音樂播放器
Comment=Plugin-based music player
Exec=musicfree-wayland %U
Icon=musicfree-wayland
Terminal=false
Type=Application
StartupWMClass=MusicFree
Categories=AudioVideo;Audio;Player;
MimeType=x-scheme-handler/musicfree;
Actions=XWayland;

[Desktop Action XWayland]
Name=Launch with XWayland
Name[zh_CN]=使用 XWayland 启动
Name[zh_TW]=使用 XWayland 啟動
Exec=musicfree-wayland --ozone-platform=x11
EOF
}
