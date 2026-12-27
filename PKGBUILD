# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=softsink-bin
pkgver=0.3.11
pkgrel=1
pkgdesc='Viewer for UVC capture cards'
url='https://github.com/ryanpetris/softsink'
arch=('x86_64')
license=('MIT')
depends=(
    'alsa-lib'
    'glibc>=2.43'
    'hicolor-icon-theme'
    'libgcc'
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
    'pipewire-audio: audio passthrough'
    'wireplumber: ALSA device discovery'
)
provides=("softsink=$pkgver")
conflicts=('softsink')
options=('!strip' '!debug')
_archive="softsink-$pkgver-1-x86_64.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
b2sums=('c7a20848a7f4b3c990349d69810e0f9c92a38479da2c9a9cd1fe3ac7ac549faecf01319dde1c52f4dba41673457e48e94ebf83a1b1a337b89c9bc4def03d68bb')

package() {
    bsdtar -xpf "$_archive" -C "$pkgdir" usr
    mv "$pkgdir/usr/share/licenses/softsink" "$pkgdir/usr/share/licenses/$pkgname"
}
