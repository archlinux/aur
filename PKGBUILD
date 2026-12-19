# Maintainer: Remco Stoeten
pkgname=kwebbol-bin
pkgver=0.1.0alpha8
pkgrel=2
_tag=0.1.0-alpha.8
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
source=("LICENSE::https://raw.githubusercontent.com/remcostoeten/kwebbol/880bb2f70d453773a22dede87745901cdbb03f4e/LICENSE")
sha256sums=('7e25a48e1220f1ad679307b851ddeba2d7951a5c956eae06d2055928fd68a556')
sha256sums_x86_64=('76514d7843ed246384a261f8d1a878e78e3643e0f1ea44d9d5dbc5583a94c25d')

package() {
    cd "kwebbol-$_tag-linux-x64"
    install -Dm755 bin/kwebbol "$pkgdir/usr/bin/kwebbol"
    install -Dm644 share/applications/kwebbol.desktop "$pkgdir/usr/share/applications/kwebbol.desktop"
    install -Dm644 share/icons/hicolor/256x256/apps/kwebbol.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/kwebbol.png"
    install -Dm644 share/icons/hicolor/scalable/apps/kwebbol.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/kwebbol.svg"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
