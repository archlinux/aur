# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.53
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
provides=('lolka-x=2.0.53')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.53-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.53/lolka-x-bin-2.0.53-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.53-x86_64.pkg.tar.zst')
sha512sums=('7171cfb7849936089e4f7033d4567a618c52e3f1eeb1efdb2acb6152c33fcd0f0fdd96f1ee846c864662aa91e85b529c76e2d315874226bbee6bdc656c77d2ad')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.53-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
