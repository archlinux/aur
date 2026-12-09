# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.61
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
provides=('lolka-x=2.0.61')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.61-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.61/lolka-x-bin-2.0.61-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.61-x86_64.pkg.tar.zst')
sha512sums=('7f6d50962af77c473c77fade9da47d436e34d5e088a8f2fa77e994d58fd3c4be7e381d4811e87e4516f9b3ae32953d6dac3e0bf57a476d78b2ef6aa37478f361')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.61-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
