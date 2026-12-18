# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=vykar-gui-bin
pkgver=0.30.0
pkgrel=2
pkgdesc="Desktop GUI for Vykar backup — Slint-based, with system tray and scheduled backups"
arch=('x86_64' 'aarch64')
options=('!debug')
url="https://github.com/borgbase/vykar"
license=('GPL-3.0-only')
# The upstream GUI binary links libstdc++/libgcc directly and uses fontconfig/freetype;
# libxkbcommon/libgl are no longer needed. xdotool is not used at runtime — the old
# .install symlinked libxdo.so.4 to libxdo.so.3 (untracked file of another package).
depends=('fontconfig' 'freetype2' 'libgcc' 'libstdc++' 'glibc')
provides=('vykar-gui')
conflicts=('vykar-gui')
source_x86_64=("vykar-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/borgbase/vykar/releases/download/v${pkgver}/vykar-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('1660d8e31e104ed302c13f7c4de602ec2bb0c1fe65c2dd861b129c2f648b3a80')
source_aarch64=("vykar-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz::https://github.com/borgbase/vykar/releases/download/v${pkgver}/vykar-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('b32a20a74ab04c19f44ca9cc42f0d17bd9c73440b45dbb5a8fed5fea5c3d5bc4')

package() {
    cd "$srcdir"
    install -Dm755 vykar-gui "$pkgdir/usr/bin/vykar-gui"

    # .desktop файл чтобы GUI появился в меню приложений
    install -dm755 "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/vykar-gui.desktop" <<EOF
[Desktop Entry]
Name=Vykar Backup
Comment=Desktop GUI for Vykar backup
Exec=vykar-gui
Icon=utilities-file-archiver
Terminal=false
Type=Application
Categories=Utility;Archiving;
EOF
}
