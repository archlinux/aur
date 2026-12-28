# Maintainer: Adiker <https://github.com/Adiker>
# Contributor: Othmane Blial <https://github.com/OthmaneBlial>

pkgname=mobarust-bin
pkgver=0.3.1
pkgrel=1
pkgdesc='Terminal and remote sessions over SSH, SFTP, RDP and VNC (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/OthmaneBlial/MobaRust'
license=('Apache-2.0')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'wayland'
  'webkit2gtk-4.1'
  'zlib'
)
optdepends=(
  'mosh: terminals that survive a change of network'
  'org.freedesktop.secrets: saved passwords in the system keychain'
)
provides=("mobarust=$pkgver")
conflicts=('mobarust')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/MobaRust-$pkgver-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/MobaRust-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('45f813fa59036171a74e424e4883591bfe1af57eff1ab35da79b683491ad6745')
sha256sums_aarch64=('b935a9d44d2354e1a28af9da5a9ceb11c0543d871a40bd3716b27f1112b2a4e4')

package() {
  local kind=x64
  [[ $CARCH == aarch64 ]] && kind=arm64

  cd "$srcdir/MobaRust-$pkgver-linux-$kind"

  install -Dm755 bin/mobarust "$pkgdir/usr/bin/mobarust"
  install -Dm755 lib/MobaRust/helpers/mobarust-rdp-helper \
    "$pkgdir/usr/lib/MobaRust/helpers/mobarust-rdp-helper"
  install -Dm755 lib/MobaRust/helpers/mobarust-vnc-helper \
    "$pkgdir/usr/lib/MobaRust/helpers/mobarust-vnc-helper"
  install -Dm644 lib/MobaRust/LICENSE "$pkgdir/usr/lib/MobaRust/LICENSE"
  install -Dm644 lib/MobaRust/NOTICE "$pkgdir/usr/lib/MobaRust/NOTICE"
  install -Dm644 lib/MobaRust/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 lib/MobaRust/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 share/applications/MobaRust.desktop \
    "$pkgdir/usr/share/applications/MobaRust.desktop"
  install -Dm644 share/icons/hicolor/512x512/apps/mobarust.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/mobarust.png"
}
