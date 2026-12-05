# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.49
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
provides=('lolka-x=2.0.49')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.49-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.49/lolka-x-bin-2.0.49-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.49-x86_64.pkg.tar.zst')
sha512sums=('fea1a6b2766803489fe6ef6c32ba74952255ec900b1688b7b692b0ae523ac04c761069da5ce6b6238458043f1b6be2045065f93ed4d64405e08fd68900f6ddef')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.49-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
