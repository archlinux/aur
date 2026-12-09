# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.54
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
provides=('lolka-x=2.0.54')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.54-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.54/lolka-x-bin-2.0.54-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.54-x86_64.pkg.tar.zst')
sha512sums=('f9fd3af20a55264e5ae7b4c38c94e5729a734cc8acfa65a2bf0c23a9a0f897d0fa25cabaf5a04071aca57b722ccef4f41607cc1aeed72b85f893d6700e629cb1')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.54-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
