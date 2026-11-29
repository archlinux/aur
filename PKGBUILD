# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.41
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
provides=('lolka-x=2.0.41')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.41-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.41/lolka-x-bin-2.0.41-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.41-x86_64.pkg.tar.zst')
sha512sums=('2765b3e90307e2ac9f5a4d3c2ee6e4e2c468059e0789d2d4c448eeee337d18ad25025afdd88e7e55c4e83fa11ce62fc530967ee245895a026194796229094f92')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.41-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
