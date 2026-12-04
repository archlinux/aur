# Maintainer: James Farr Gomez <james@nertwork.com>
pkgname=bluepill-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="BluePill — Native Linux/Wayland Qt6/QML desktop & CLI client for iMessage, RCS, and SMS (prebuilt binary)"
arch=('x86_64')
url="https://github.com/nertwork/bluepill"
license=('MIT')
provides=('bluepill' 'imsg')
conflicts=('bluepill' 'imsg')
replaces=('imsg')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-multimedia' 'qt6-wayland' 'libnotify')
optdepends=(
    'qt6-multimedia-ffmpeg: Native in-process FFmpeg audio playback backend'
    'libheif: Fast HEIC/HEIF photo attachment decoding'
    'imagemagick: Fallback HEIC/AVIF image conversion'
    'libsecret: Secret Service keyring lookup via secret-tool'
    'pipewire-pulse: Notification sound playback (paplay)'
)
options=('!strip' '!debug')
source=("bluepill-${pkgver}-1-x86_64.pkg.tar.zst::https://github.com/nertwork/bluepill/releases/download/v${pkgver}/bluepill-${pkgver}-1-x86_64.pkg.tar.zst")
noextract=("bluepill-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums=('22dcb52da9bc6109a51e64ce840e8c380ae1dcb052c1ab7a456cbfc4cde7c6a5')

package() {
    tar --zstd -xf "$srcdir/bluepill-${pkgver}-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
}
