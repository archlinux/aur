# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.62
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
provides=('lolka-x=2.0.62')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.62-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.62/lolka-x-bin-2.0.62-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.62-x86_64.pkg.tar.zst')
sha512sums=('956ceb81172a8b92ea69a14e8f21ca5898c3ac2927a9edeae524ce426f7b72f9a8a7ab3bf5b5612d740eeed7dd911c451dce47840b372225a0c33b2e6a338315')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.62-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
