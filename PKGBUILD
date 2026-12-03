# Maintainer: Nico <d3sox at protonmail dot com>
pkgname=tunnelto-bin
_pkgname=${pkgname%-bin}
pkgver=0.2.1
pkgrel=1
pkgdesc="Expose your local web server to the internet with a public URL"
arch=('x86_64' 'aarch64')
url="https://tunnelto.dev/"
license=('MIT')
depends=('gcc-libs' 'glibc')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
_url="https://github.com/tunneltodev/$_pkgname/releases/download/$pkgver"
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_url/Linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_url/Linux-aarch64.tar.gz")
sha256sums_x86_64=('a3c489f644772dd3a6442e928e8be1ae7ef0cc7339c27465532359be38ba8e39')
sha256sums_aarch64=('7a7a55a1d42f8a71cfb475b5d3f61628d863218264a14189ac80cf0b15d1c904')

package() {
  # tunn is the new command name, tunnelto is kept upstream as an alias
  install -Dm755 app/tunn app/tunnelto -t "$pkgdir/usr/bin"
}
