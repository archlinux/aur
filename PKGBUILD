# Maintainer: Athulkrishna <athulkrishnasv2015@gmail.com>
pkgname=ardia-bin
_upstream_url=https://github.com/ardia-browser/ardia
_distname=Ardia
_linux_arch_x86_64=x64
_asset_ext=tar.xz
pkgver=0.2.52
pkgrel=2
pkgdesc="A Chromium-based browser with Arc's sidebar and Dia's polish (prebuilt binary)"
arch=('x86_64')
url="https://ardia.dev"
license=('GPL-3.0-only')
depends=(
  'alsa-lib' 'at-spi2-core' 'bubblewrap' 'cairo' 'curl' 'dbus' 'expat' 'fontconfig' 'freetype2' 'glib2' 'glibc' 'gtk3'
  'hicolor-icon-theme' 'libcups' 'libgcc' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
  'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'mesa' 'nspr' 'nss' 'openssl' 'openssl-3' 'pango' 'polkit' 'systemd-libs'
  'ttf-liberation' 'vulkan-icd-loader' 'wayland' 'xdg-utils'
)
optdepends=(
  'libsecret: encrypt saved passwords with the Secret Service keyring'
  'kwallet: encrypt saved passwords with KWallet'
  'polkit-gnome: a polkit agent to confirm it is you before secrets are shown'
)
provides=('ardia')
conflicts=('ardia')
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver.tar.xz::https://github.com/ardia-browser/ardia/releases/download/v${pkgver}/Ardia-${pkgver}-linux-x64.tar.xz")
sha256sums_x86_64=('e0cd7236df2c0fb97c758a1a8fb88cbef0be6418cd801cb9b13492346a9b4414')

package() {
	"$srcdir/ardia/install.sh" --prefix /usr --destdir "$pkgdir"
	if [ -f "$pkgdir/usr/lib/ardia/chrome-sandbox" ]; then
		chmod 4755 "$pkgdir/usr/lib/ardia/chrome-sandbox"
	fi
	printf '%s\n' pacman > "$pkgdir/usr/lib/ardia/package-manager"
}
