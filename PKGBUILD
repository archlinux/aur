# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.77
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
provides=('lolka-x=2.0.77')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.77-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.77/lolka-x-bin-2.0.77-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.77-x86_64.pkg.tar.zst')
sha512sums=('2e9f59fb71856be7d1f33be1e54a970d8556b44a10a8ed1fb762625e0aacf027c1fbb0e8552cba56721f78dd647e45d69244829a7ff0471284e4f84bdf9fa2ab')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.77-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
