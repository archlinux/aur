# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.83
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
  'nss'
  'alsa-lib'
  'libxkbfile'
)
optdepends=(
  'intel-media-driver: hardware video encoding/decoding (VAAPI) on Intel'
  'libva-intel-driver: hardware video encoding/decoding (VAAPI) on Intel up to Haswell'
  'nvidia-utils: hardware video encoding (NVENC) on NVIDIA'
  'gtk3: native GTK dialogs and theme'
)
provides=('lolka-x=2.0.83')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.83-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.83/lolka-x-bin-2.0.83-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.83-x86_64.pkg.tar.zst')
sha512sums=('7cb6ca5297a5cf63341f30ebd30b6391ae0bb940aea846cf9b8180b777599ae72bdfdf98c996ff5a341f240f1b99e907ad91a9c068a5948d2221833e63d6c0b9')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.83-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
