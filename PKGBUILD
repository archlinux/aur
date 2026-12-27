# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.81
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
provides=('lolka-x=2.0.81')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.81-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.81/lolka-x-bin-2.0.81-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.81-x86_64.pkg.tar.zst')
sha512sums=('72585dcfe284cf03f10cca491be9c4ad7d4b857940680ab581981417c36a5d3e28d3f91f86439a155c5c7e5aca192a09e0aa063d301557193cfc675a40b5d93b')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.81-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
