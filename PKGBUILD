# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=vykar-gui-bin
pkgver=0.31.0
pkgrel=1
pkgdesc="Desktop GUI for Vykar backup — Slint-based, with system tray and scheduled backups"
arch=('x86_64')
options=('!debug')
url="https://github.com/borgbase/vykar"
license=('GPL-3.0-only')
# The upstream GUI binary links libstdc++/libgcc directly and uses fontconfig/freetype;
# libxkbcommon/libgl are no longer needed. xdotool is not used at runtime — the old
# .install symlinked libxdo.so.4 to libxdo.so.3 (untracked file of another package).
depends=('fontconfig' 'freetype2' 'libgcc' 'libstdc++' 'glibc')
provides=('vykar-gui')
conflicts=('vykar-gui')
# 0.31.0 ships the GUI in a separate asset (vykar-gui-...) and only for x86_64;
# the generic vykar-v... archives now contain only the CLI and server.
source=("vykar-gui-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/borgbase/vykar/releases/download/v${pkgver}/vykar-gui-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('8c5c23bdd3fe4d979150cd5b6758446d009e5c6083f6e7ab866996089dac7de7')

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
