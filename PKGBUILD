# Maintainer: actuallyaridan <https://github.com/actuallyaridan>
#
# This is the source of truth for the AUR package. On release,
# .github/workflows/release.yml injects the real pkgver and sha256sums,
# generates .SRCINFO, and pushes both to the AUR. The two values below are
# placeholders; everything else is used verbatim.

pkgname=linux-explorer
pkgver=3.1
pkgrel=1
pkgdesc="A faithful recreation of Windows 7's Explorer and Control Panel"
arch=('x86_64')
url="https://github.com/actuallyaridan/linux-explorer"
license=('GPL-3.0-only')
depends=('qt6-base' 'qt6-multimedia' 'kio' 'kcoreaddons' 'kconfig'
         'kwidgetsaddons' 'kwindowsystem' 'knotifications' 'kstatusnotifieritem' 'solid' 'libaero-qt'
         'libcups' 'fontconfig' 'openssl' 'zlib' 'pacman-contrib')
optdepends=('kio-extras: real search, and archives that open as folders'
            'kio-admin: Open as Administrator'
            'ark: Send to Compressed (zipped) folder'
            'ffmpegthumbs: thumbnails for video'
            'kdegraphics-thumbnailers: thumbnails for PDF and RAW'
            'kdenetwork-filesharing: Samba browsing behind Map network drive'
            'polkit: installing and uninstalling programs from the Control Panel'
            'yay: reinstalling AUR programs from Programs and Features'
            'ufw: firewall status on the Firewall page of the Control Panel'
            '7zip: Windows 7 theme pictures from a Windows 7 disc'
            'krdp: Remote settings on the System page of the Control Panel'
            'btrfs-assistant: System protection on the System page'
            'timeshift: System protection on the System page, instead of btrfs-assistant'
            'linux-devmgmt: Devices and Printers in the Control Panel'
            'orca: Start Narrator in the Ease of Access Center'
            'plasma-keyboard: Start On-Screen Keyboard in the Ease of Access Center'
            'speech-dispatcher: reads the Ease of Access Center aloud'
            'espeak-ng: a voice for speech-dispatcher')
# The Control Panel used to be its own package, which installed the same
# start menu entry and is replaced by this one
provides=('linux-control')
conflicts=('linux-control')
replaces=('linux-control')
makedepends=('cmake' 'ninja')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('841035fce4ad85a5aa85c13fd425f83d842e09fe03c405dfbd09c3ee6ab0587d')

build() {
    cmake -S "$pkgname-$pkgver" -B build \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
