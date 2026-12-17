# Maintainer: Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com>

pkgname=gtw-bin
_pkgname=gtw
pkgver=0.2.8
pkgrel=1
pkgdesc='Wikipedia in your terminal: cached reading, rich rendering, inline media, and offline lists (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/craftty-org/gtw'
license=('GPL-3.0-only')
depends=('alsa-lib' 'gcc-libs' 'glibc')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/gtw-arch-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/gtw-arch-aarch64.tar.gz")
sha256sums_x86_64=('6cb38ac3fc3c3e91aa90266e621f98edae42ff89ee62aa46e63acc321ac1ac4f')
sha256sums_aarch64=('4099b39b0a1206d5cb804e440419d338eff11f9f08798fe06549e02ab07fe33d')

package() {
  cd "$srcdir/gtw-arch-$CARCH"
  install -Dm755 bin/gtw "$pkgdir/usr/bin/gtw"
  install -Dm644 man/man1/gtw.1 "$pkgdir/usr/share/man/man1/gtw.1"
  install -Dm644 completions/gtw.bash "$pkgdir/usr/share/bash-completion/completions/gtw"
  install -Dm644 completions/_gtw "$pkgdir/usr/share/zsh/site-functions/_gtw"
  install -Dm644 completions/gtw.fish "$pkgdir/usr/share/fish/vendor_completions.d/gtw.fish"
}
