# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.75
pkgrel=1
pkgdesc='Native desktop client for lolka.app - chat and voice with friends'
arch=('x86_64')
url='https://lolka.app'
license=('LicenseRef-LolkaX')
depends=(
  'glibc'
  'gcc-libs'
  'glib2'
  'dbus'
  'fontconfig'
  'krb5'
  'libssl.so=3-64'
  'libpulse'
  'libpipewire'
  'xdg-utils'
  'mesa'
  'libxtst'
  'libxrandr'
  'libxcomposite'
  'libxdamage'
  'xcb-util-cursor'
  'xcb-util-wm'
  'xcb-util-keysyms'
  'libxkbcommon-x11'
  'hicolor-icon-theme'
  'libva'
  'libxss'
  'nss'
  'alsa-lib'
  'libxkbfile'
)
optdepends=(
  'intel-media-driver: hardware video encoding/decoding (VAAPI) on Intel'
  'libva-intel-driver: hardware video encoding/decoding (VAAPI) on Intel up to Haswell'
  'nvidia-utils: hardware video encoding (NVENC) on NVIDIA'
  'gtk3: native GTK dialogs and theme'
)
provides=('lolka-x=2.0.75')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.75-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.75/lolka-x-bin-2.0.75-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.75-x86_64.pkg.tar.zst')
sha512sums=('e256956cbdd7f4735c8f3dc4aaa4ec9275e5c9b0ee357aa1f8a446e59a6cfe729792d1e5f56cfe04a4ba9e5c7d38d089b5e167ff28f1ec740001b849282f3c47')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.75-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
