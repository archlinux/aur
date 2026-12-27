# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.80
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
provides=('lolka-x=2.0.80')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.80-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.80/lolka-x-bin-2.0.80-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.80-x86_64.pkg.tar.zst')
sha512sums=('6e61a34cd21d6a78e2dfbda101c5431b3c70cbbc4866e848cddd3d35acec32db1114fe25919ed892e8f45c742029eb2c83d86b90b0178f2206ff20c06f5c5d71')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.80-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
