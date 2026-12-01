# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.44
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
provides=('lolka-x=2.0.44')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.44-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.44/lolka-x-bin-2.0.44-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.44-x86_64.pkg.tar.zst')
sha512sums=('e3f6a3c7389fa955477a42af343241cc198ef0aeec9123f059a3111514ba11f59aed37c2029b0bb637011a4d195cfe555d6b87d48552879bd20ebcfd7df75bde')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.44-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
