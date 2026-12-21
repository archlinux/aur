# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-bin
pkgver=0.1.17
pkgrel=1
pkgdesc='iPod sync tool for music and music videos'
arch=('x86_64')
url='https://github.com/atmosphera-dev/iput'
license=('GPL-3.0-or-later')
depends=(
    'qt6-base>=6.8' 'qt6-declarative>=6.8' 'qt6-svg' 'libgpod' 'taglib>=2.0' 'sqlite'
    'ffmpeg' 'libavformat.so=63-64' 'libavcodec.so=63-64' 'libavutil.so=61-64'
    'libswscale.so=10-64' 'libswresample.so=7-64' 'sdl2'
    'glib2' 'udisks2' 'noto-fonts-cjk' 'ttf-liberation'
)
optdepends=(
    'xdg-desktop-portal: choose folders and cover images in the app'
    'xdg-desktop-portal-gtk: file chooser for GTK-based desktops'
    'xdg-desktop-portal-kde: file chooser for KDE Plasma'
)
provides=("iput=${pkgver}" 'iput-cli')
conflicts=('iput' 'iput-git' 'iput-cli' 'iput-cli-bin' 'iput-cli-git')
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}/iput-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('eae48f1c2d53fbd0574f1fc7b5b1547faf30cf45d15369cf975a90484d99a4d2')

package() {
    cp -a "${srcdir}/iput-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}
