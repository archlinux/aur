# Maintainer: Minnow Contributors <noreply@example.com>
pkgname=minnow-bin
pkgver=2.0.1
pkgrel=1
pkgdesc="A simple, lightweight file manager for KDE (prebuilt binary)"
arch=('x86_64')
url="https://frgjo.voten.me/Voten641/minnow"
license=('GPL-3.0-or-later')
depends=('fontconfig' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'shared-mime-info' 'hicolor-icon-theme')
optdepends=('breeze-icons: the icons Minnow is designed around'
            'udisks2: mounting removable drives and disk images'
            'polkit: Act as Administrator (admin:///)'
            'kdeconnect: Send To your phone and other devices'
            'bluedevil: Send To over Bluetooth'
            'xdg-utils: Send by Email'
            'smbclient: browsing smb:// (Windows/Samba) network folders'
            'ffmpegthumbnailer: video thumbnails'
            'git: version control status on icons'
            'avahi: finding servers for the Network place')
provides=('minnow')
conflicts=('minnow')
# grabs the tarball built by the Forgejo release-binary workflow (archlinux:latest container, so ABI matches)
source=("$pkgname-$pkgver.tar.gz::https://frgjo.voten.me/Voten641/minnow/releases/download/v$pkgver/minnow-v$pkgver-x86_64.tar.gz")
sha256sums=('ee6d03a29db479664cdfe3b3f4992bb88ecd879d532bc879f0d3dacebe42f9f6')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
}
