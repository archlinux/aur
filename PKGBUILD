# Maintainer: Remco Stoeten
pkgname=kiekje-bin
pkgver=0.1.0alpha14
pkgrel=1
_tag=0.1.0-alpha.14
pkgdesc='Capture, mark up and keep screenshots (release binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/remcostoeten/kiekje'
license=('MIT' 'OFL-1.1')
depends=('gtk4' 'wayland' 'glib2' 'cairo' 'pango' 'fontconfig' 'gdk-pixbuf2' 'graphene' 'gcc-libs' 'glibc')
optdepends=(
    'xdg-desktop-portal: capture and global shortcuts through the portal'
    'gst-plugins-base: capture sound'
    'gst-plugins-good: capture sound through PulseAudio, and screen recording'
    'gst-plugin-pipewire: screen recording'
    'tesseract: copying the text in a region'
    'tesseract-data-eng: English for text capture; add tesseract-data-nld and others for more languages'
)
provides=('kiekje')
conflicts=('kiekje')
options=('!strip' '!debug')
source_x86_64=("kiekje-$_tag-x86_64-linux.tar.gz::$url/releases/download/v$_tag/kiekje-$_tag-x86_64-linux.tar.gz")
source_aarch64=("kiekje-$_tag-aarch64-linux.tar.gz::$url/releases/download/v$_tag/kiekje-$_tag-aarch64-linux.tar.gz")
sha256sums_x86_64=('2a15155fe0c70e9f4d1cb99e2da2dbbbc205d83aca5d5506b7c005565ffc5fe0')
sha256sums_aarch64=('34b7a4b2cd7d88e5deeed8edf9e08f5aa3c92636c900e51a5c9a1cba9484aa7f')

package() {
    cd "kiekje-$_tag-$CARCH-linux"
    DESTDIR="$pkgdir" PREFIX=/usr packaging/install.sh ./kiekje
}
