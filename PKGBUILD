# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.88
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
provides=('lolka-x=2.0.88')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.88-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.88/lolka-x-bin-2.0.88-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.88-x86_64.pkg.tar.zst')
sha512sums=('99cedef2a39e46d68d22cee3d0cf45559fae6776fdf87c7b8b900b23e7791feb45cd80d53b18bb0434688502054d715725f6e0f767c4b72f5ceff31ab7264d62')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.88-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
