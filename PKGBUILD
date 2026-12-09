# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.55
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
provides=('lolka-x=2.0.55')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.55-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.55/lolka-x-bin-2.0.55-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.55-x86_64.pkg.tar.zst')
sha512sums=('2187eda8d20db51dc5b58115f66d159483c30ad559893b3f6a5f4cd8442903b5e49816dbb88dd5c09b0c9f0a74dcb07ff0256afa5c5c50b30e2b332612f3dc88')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.55-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
