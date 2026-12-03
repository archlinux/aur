# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.48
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
)
optdepends=(
  'intel-media-driver: hardware video encoding/decoding (VAAPI) on Intel'
  'libva-intel-driver: hardware video encoding/decoding (VAAPI) on Intel up to Haswell'
  'nvidia-utils: hardware video encoding (NVENC) on NVIDIA'
  'gtk3: native GTK dialogs and theme'
)
provides=('lolka-x=2.0.48')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.48-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.48/lolka-x-bin-2.0.48-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.48-x86_64.pkg.tar.zst')
sha512sums=('18b96a41b53d9b17b23399f5a32d6154548d2c4a06743388ca6c6a5e8a7900fe71a3a370654ab036c6f111c2a0665acdc67e14f5f82cecd7960a4b7f963d038d')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.48-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
