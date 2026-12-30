# Maintainer: aman-sanin <amansaninkmct@gmail.com>
pkgname=phantimer-bin
_pkgname=phantimer
pkgver=0.1.5
pkgrel=1
pkgdesc="A ghost timer window spawner for Hyprland (prebuilt binary)"
arch=('x86_64')
url="https://github.com/aman-sanin/phantimer"
license=('MIT')
depends=('hyprland')
optdepends=('foot: The default terminal emulator used')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug' '!strip')
noextract=("$_pkgname-$pkgver")
source=(
  "$_pkgname-$pkgver::$url/releases/download/v$pkgver/$_pkgname"
  "$_pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/aman-sanin/phantimer/v$pkgver/LICENSE"
)
sha256sums=('dcb1d06a1b3e8c30cf986001b292def745c4dbd2d5dc706c74dd22fde738fb62'
            '9a84e2331a2a8784d1ce3c16de401ea5d17a3ec1ad5ef31f0f3ef560022bb9f3')

package() {
  # Install the prebuilt binary
  install -Dm755 "$_pkgname-$pkgver" "$pkgdir/usr/bin/$_pkgname"

  # Install the license (Required by Arch policy)
  install -Dm644 "$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
