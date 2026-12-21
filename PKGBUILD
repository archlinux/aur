# Maintainer: local package
# Repackages the official Linux release archive, so no Go build is needed.
pkgname=finallyshell-bin
_pkgname=finallyshell
pkgver=0.6.0
pkgrel=2
pkgdesc='SSH client with FinalShell-like layout and vertical session tabs, built with Go and MyGo'
arch=('x86_64' 'aarch64')
url='https://github.com/TooonyChen/finallyshell'
license=('custom:PolyForm-Noncommercial-1.0.0')
depends=('webkit2gtk-4.1')
makedepends=('imagemagick')
optdepends=(
  'libayatana-appindicator: tray icon'
  'libsecret: store passwords in the Secret Service keyring'
  'gnome-keyring: Secret Service provider for stored passwords'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=(!strip)
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('c4a87b252abe3b2bc4299bfe401984f5bb50e8249a82f136e2b85ba5e4e4486d')
sha256sums_aarch64=('8c4ee2c86d62d142e931b023c897f971fae2ce5e99f613429d53783f5c3c59dd')

package() {
  # The binary loads libghostty-vt.so from its own directory, so both stay together.
  local appdir="$pkgdir/usr/lib/$_pkgname"
  install -Dm755 "$srcdir/$_pkgname" "$appdir/$_pkgname"
  install -Dm755 "$srcdir/libghostty-vt.so" "$appdir/libghostty-vt.so"

  # os.Executable resolves the symlink, so the library is still found.
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  # hicolor declares sizes up to 512x512 only; an icon in its undeclared 1024x1024
  # directory is invisible to KDE's and GTK's icon loaders.
  install -d "$pkgdir/usr/share/icons/hicolor/512x512/apps"
  magick "$srcdir/$_pkgname.png" -resize 512x512 "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  install -Dm644 "$srcdir/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
  install -Dm644 "$srcdir/THIRD_PARTY_LICENSES.txt" "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.txt"
}
