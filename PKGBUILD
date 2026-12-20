# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-bin
pkgver=0.6.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with terminal and desktop interfaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig'
         'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb' 'libx11'
         'vulkan-icd-loader' 'vulkan-driver')
provides=("mcbtodo=$pkgver")
conflicts=('mcbtodo')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-desktop-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-desktop-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-desktop-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-desktop-linux-aarch64.tar.gz")
sha256sums_x86_64=('36a078275dca3298d0216087186a33ef69a5bb97ac58a688adaa6753f22c2506')
sha256sums_aarch64=('ce78b017c6d290d76b0034eb9220ecb907d33817d327e12d31358cd5961fbdf9')

package() {
  cd "$srcdir/mcbtodo-desktop-linux-$CARCH"
  local program file
  for program in mcb mcbtodo mcbtodo-daemon mcbtodo-worker mcbtodo-gui; do
    install -Dm755 "usr/bin/$program" "$pkgdir/usr/bin/$program"
  done
  for file in usr/share/applications/mcbtodo.desktop usr/lib/systemd/user/mcbtodo-daemon.service \
              usr/share/licenses/mcbtodo/{LICENSE,third-party-notices.md}; do
    install -Dm644 "$file" "$pkgdir/$file"
  done
}
