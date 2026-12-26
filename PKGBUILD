# Maintainer: Remco Stoeten
pkgname=kwebbol-bin
pkgver=0.1.0alpha.9
pkgrel=1
_tag=0.1.0-alpha.9
pkgdesc='A desktop client for WhatsApp (release binary)'
arch=('x86_64')
url='https://github.com/remcostoeten/kwebbol'
license=('MIT')
depends=('alsa-lib' 'dbus' 'gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=(
    'org.freedesktop.secrets: keeps the database key, such as gnome-keyring or kwallet'
    'ffmpeg: voice notes, sending videos and GIFs, and the camera test'
)
provides=('kwebbol')
conflicts=('kwebbol')
options=('!strip' '!debug')
source_x86_64=("kwebbol-$_tag-linux-x64.tar.gz::$url/releases/download/v$_tag/kwebbol-$_tag-linux-x64.tar.gz")
sha256sums_x86_64=('93de8d577118dfe5b540f1c9a9477834eea497521f913b76055ea2bf89e187a2')

package() {
    cd "kwebbol-$_tag-linux-x64"
    install -Dm755 bin/kwebbol "$pkgdir/usr/bin/kwebbol"
    install -Dm644 share/applications/kwebbol.desktop "$pkgdir/usr/share/applications/kwebbol.desktop"
    install -Dm644 share/icons/hicolor/256x256/apps/kwebbol.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/kwebbol.png"
    install -Dm644 share/icons/hicolor/scalable/apps/kwebbol.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/kwebbol.svg"
    install -Dm644 share/licenses/kwebbol/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
