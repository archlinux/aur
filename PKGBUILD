# Maintainer: aura-deak <aura-deak@users.noreply.github.com>
# AUR 仓库名只允许小写字母数字与 @.+-_，故 _pkgname 用小写变体；
# 上游项目名（GitHub repo / 安装路径 / 启动器）仍为 lyrics-overlay-xesam-asText。
pkgname=lyrics-overlay-xesam-astext
_pkgname=lyrics-overlay-xesam-asText
pkgver=1.0
pkgrel=1
pkgdesc="MPRIS xesam:asText 歌词的 Wayland 悬浮显示端（layer-shell 悬浮歌词）"
arch=("any")
url="https://github.com/aura-deak/lyrics-overlay-xesam-asText"
license=("GPL-2.0-or-later")
depends=(
    "python"
    "python-gobject"
    "python-cairo"
    "gtk4"
    "gtk4-layer-shell"
    "python-dbus"
)
source=("$_pkgname-$pkgver.tar.gz::https://github.com/aura-deak/$_pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('397c71f1e44f7b5a0866fd1eeb5bb16945934d1fa39a1372e35bc8f0d0100dfb')

package() {
    cd "$srcdir/$_pkgname-$pkgver"

    # 启动器与实现包
    install -Dm755 "$_pkgname" \
        "$pkgdir/usr/bin/$_pkgname"
    install -d "$pkgdir/usr/lib/$_pkgname"
    cp -a lyrics_overlay/*.py "$pkgdir/usr/lib/$_pkgname/lyrics_overlay/"
    install -Dm644 lyrics_overlay/__init__.py \
        "$pkgdir/usr/lib/$_pkgname/lyrics_overlay/__init__.py"

    # 托盘内嵌图标数据（运行时 import，无需 Pillow）
    if [ -f tray_icons.py ]; then
        install -Dm644 tray_icons.py "$pkgdir/usr/lib/$_pkgname/tray_icons.py"
    fi

    # 图标与文档
    install -Dm644 icons/icon128.png \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/$_pkgname.png"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
