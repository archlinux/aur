# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=better-selector-bin
_pkgname=better-selector
pkgver=0.2.0
pkgrel=1
pkgdesc='Screen-share picker for xdg-desktop-portal-hyprland that remembers what each app shares (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/better-selector'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'glib2'
  'glibc'
  'gtk3'
  'libgcc'
  'libstdc++'
  'wayland'
)
optdepends=(
  'slurp: share a region of a screen'
  'xdg-desktop-portal-hyprland: the portal of Hyprland, which starts the picker'
  'xdg-desktop-portal-wlr: the portal of wlroots compositors, which starts the picker with --wlr'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The release binary is built on Arch Linux by the GitHub workflow and already stripped.
options=('!debug' '!strip')
# Release tags have no "v" prefix.
source_x86_64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('4855326063421e84ee7d5aa2d60fbb5aac2dcaa560b4995fe66c562a7a3fcae3')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 bin/better-selector -t "$pkgdir/usr/bin"
  install -Dm644 lib/systemd/user/better-selector.service -t "$pkgdir/usr/lib/systemd/user"
  find share -type f -exec install -Dm644 {} "$pkgdir/usr/{}" \;
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
