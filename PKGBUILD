# Maintainer: Lolka LLC <support@lolka.app>
# Contributor: Mikhail Velichko <efklid@gmail.com>

pkgname=lolka-x-bin
pkgver=2.0.50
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
provides=('lolka-x=2.0.50')
conflicts=('lolka-x')
options=('!strip' '!debug')
source=('lolka-x-2.0.50-x86_64.pkg.tar.zst::https://cdn.lolka.app/desktop/linux/2.0.50/lolka-x-bin-2.0.50-1-x86_64.pkg.tar.zst')
noextract=('lolka-x-2.0.50-x86_64.pkg.tar.zst')
sha512sums=('85b172be69dbc1e5edfe1ba7a0d277985670463e8af4b0bee2dd155bbba0880ca26e1b26114d8d824946b8fc04516e9ce5ad02833192d4cd7c27854b7f7e7d26')

package() {
  bsdtar -xpf "${srcdir}/lolka-x-2.0.50-x86_64.pkg.tar.zst" -C "${pkgdir}" \
    --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.PKGINFO' --exclude='.INSTALL' --exclude='.CHANGELOG'
}
