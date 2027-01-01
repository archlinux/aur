# Maintainer: Kamil Pomykała <kpomykala2002@gmail.com>

pkgname=sharex-gpui-bin
pkgver=0.6.0
pkgrel=1
pkgdesc='Screenshot, screen recording and file sharing tool (GPUI build, upstream binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/ShareX/ShareX-GPUI'
license=('GPL-3.0-or-later')
depends=(
  'fontconfig'
  'freetype2'
  'glibc'
  'hicolor-icon-theme'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libpipewire'
  'libstdc++'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'mesa'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'glib2: desktop integration through gio/gsettings'
  'krb5: GSSAPI authentication'
  'libpulse: audio recording'
  'libsecret: store credentials in the system keyring'
  'libva: hardware accelerated H.264 encoding'
  'xdg-desktop-portal: screen capture and hotkeys on Wayland'
  'xdg-utils: open files and links'
)
provides=('sharex')
conflicts=('sharex')
options=('!strip' '!debug')

_release="$url/releases/download/v$pkgver"
source_x86_64=("$pkgname-$pkgver-x86_64.deb::$_release/ShareX-$pkgver-linux-x64.deb")
source_aarch64=("$pkgname-$pkgver-aarch64.deb::$_release/ShareX-$pkgver-linux-arm64.deb")
noextract=("$pkgname-$pkgver-x86_64.deb" "$pkgname-$pkgver-aarch64.deb")
sha256sums_x86_64=('3833473615f4d59fd762ea4100fb617ad1dcb46ac41fec83de466a5daf05de11')
sha256sums_aarch64=('ad5801a355073014bc853de27acba78c460a6e77dbf7911921e57d72451a7637')

package() {
  bsdtar -O -xf "$pkgname-$pkgver-$CARCH.deb" data.tar.gz | bsdtar -C "$pkgdir" -xzf -

  mv "$pkgdir/usr/share/licenses/sharex" "$pkgdir/usr/share/licenses/$pkgname"
}
