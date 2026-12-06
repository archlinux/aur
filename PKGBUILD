# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.51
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
provides=('lolka-x=2.0.51')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.51-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.51/lolka-x-bin-2.0.51-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.51-x86_64.pkg.tar.zst')
sha512sums=('adb59524bddfac42d991566d6d0d48f1f8a5cfad94ca27583cb5b3b82796efb8af4885b08bcb1ada041df4a4710672b5087067e77d176f0b711a3ff711b3fde9')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.51-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
