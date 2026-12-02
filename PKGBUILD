# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.46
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
provides=('lolka-x=2.0.46')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.46-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.46/lolka-x-bin-2.0.46-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.46-x86_64.pkg.tar.zst')
sha512sums=('904ddd493abae74c836c1b4f7755ff4ad453a45920395ae0fc44ddca63de9575cbffea228d029ed01932056bcbe07e29957f36b3ee1d2a6229b4a0e512d7c6c2')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.46-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
