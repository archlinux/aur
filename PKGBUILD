# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.47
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
provides=('lolka-x=2.0.47')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.47-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.47/lolka-x-bin-2.0.47-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.47-x86_64.pkg.tar.zst')
sha512sums=('2e6ee40b0d93e2716180349cada2c79daef02ca7b54d5ef8035f42776ab7a1b46fde43e5ebf3d7d8c37e714e008cb3b7797f4d68182b9817535e2c4784dff4ca')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.47-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
