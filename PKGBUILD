# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.42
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
provides=('lolka-x=2.0.42')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.42-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.42/lolka-x-bin-2.0.42-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.42-x86_64.pkg.tar.zst')
sha512sums=('6b8d7f0d08fbc71502dd016371c927a3833e5e1fdfc091b4a578c8c23e6873dc94cdf6388e0fccdc7510df47361b50bb0947608bc08582190643efa22de3c58e')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.42-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
