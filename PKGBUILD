# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.65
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
)
optdepends=(
  'intel-media-driver: hardware video encoding/decoding (VAAPI) on Intel'
  'libva-intel-driver: hardware video encoding/decoding (VAAPI) on Intel up to Haswell'
  'nvidia-utils: hardware video encoding (NVENC) on NVIDIA'
  'gtk3: native GTK dialogs and theme'
)
provides=('lolka-x=2.0.65')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.65-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.65/lolka-x-bin-2.0.65-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.65-x86_64.pkg.tar.zst')
sha512sums=('b1e400ca63f8023727b81500c50773227a069c6d96f90f33477bee68afa0733b0d914b6f638689437e5029ac1e125fbba96ec85d398019e60ef887d0efdd426f')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.65-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
