# Maintainer: Adiker <https://github.com/Adiker>
# Contributor: Devolutions Inc. <https://github.com/Devolutions>

pkgname=unigetui-bin
pkgver=2027.1.0
pkgrel=1
pkgdesc='Unified graphical interface for CLI package managers (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/Devolutions/UniGetUI'
license=('MIT')
depends=(
  'dbus'
  'fontconfig'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'icu'
  'libgl'
  'libice'
  'libsm'
  'libx11'
  'libxcursor'
  'libxext'
  'libxi'
  'libxrandr'
  'openssl'
  'zlib'
)
optdepends=(
  'zenity: graphical password prompt for sudo elevation'
  'polkit: fallback elevation via pkexec'
  'flatpak: manage Flatpak packages'
  'paru: manage AUR packages'
  'yay: manage AUR packages'
)
provides=("unigetui=$pkgver")
conflicts=('unigetui')
options=('!strip' '!debug')
source=('LICENSE')
source_x86_64=("$pkgname-$pkgver-linux-x64.deb::$url/releases/download/v$pkgver/UniGetUI.linux-x64.deb")
source_aarch64=("$pkgname-$pkgver-linux-arm64.deb::$url/releases/download/v$pkgver/UniGetUI.linux-arm64.deb")
sha256sums=('c964ed05e0765a627748af406cc4d46ad79562aeeeed31b8838c5135dd65d336')
sha256sums_x86_64=('81ef3cb42c7e8cef0c81db81f7463c3d717784ae0c1eb01f5da4db0075457f68')
sha256sums_aarch64=('79d9ba7848c1b76a4778e95779ad600b711256bf4001224c29cd3d6bf8daed9b')

package() {
  bsdtar --no-same-owner -xf "$srcdir"/data.tar.* -C "$pkgdir/"

  install -dm755 "$pkgdir/usr/lib"
  mv "$pkgdir/opt/unigetui" "$pkgdir/usr/lib/unigetui"
  rmdir "$pkgdir/opt"

  sed -i 's|/opt/unigetui/|/usr/lib/unigetui/|g' \
    "$pkgdir/usr/bin/unigetui" \
    "$pkgdir/usr/bin/uniget"

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [[ -f "$pkgdir/usr/lib/unigetui/THIRD-PARTY-NOTICES.txt" ]]; then
    install -Dm644 "$pkgdir/usr/lib/unigetui/THIRD-PARTY-NOTICES.txt" \
      "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  fi
}
