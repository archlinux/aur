# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=softscreen-bin
pkgver=0.2.3
pkgrel=1
pkgdesc='Share and receive screens on the local network'
url='https://github.com/ryanpetris/softscreen'
arch=('x86_64')
license=('MIT')
depends=(
    'alsa-lib'
    'glib2'
    'glibc>=2.43'
    'gst-plugin-pipewire'
    'gst-plugins-bad'
    'gst-plugins-bad-libs'
    'gst-plugins-base'
    'gst-plugins-base-libs'
    'gst-plugins-good'
    'gstreamer'
    'hicolor-icon-theme'
    'libgcc'
    'libnice'
    'libpipewire'
    'libxkbcommon'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
optdepends=(
    'libx11: X11 display support'
    'libxcb: X11 display support'
    'libxcursor: X11 display support'
    'libxi: X11 display support'
    'libxkbcommon-x11: X11 display support'
    'xdg-desktop-portal: Wayland screen capture with a ScreenCast backend'
    'zenity: X11 pickers without a desktop portal'
)
provides=("softscreen=$pkgver")
conflicts=('softscreen')
options=('!strip' '!debug')
_archive="softscreen-$pkgver-1-x86_64.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
b2sums=('c846395ed817f9452e5e1f0e3100fc054590d2305ac178696f26c2e393cd0a298da2feeb594ca7d7ae98881d04f0aaff4b601af22068a33b93d466b5ea7b7e77')

package() {
    bsdtar -xpf "$_archive" -C "$pkgdir" usr
    mv "$pkgdir/usr/share/licenses/softscreen" "$pkgdir/usr/share/licenses/$pkgname"
}
