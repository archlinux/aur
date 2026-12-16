# Maintainer: Arian Pieroni <rizelloyd@gmail.com>

_pkgname=kryshell
pkgname=kryshell-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="A cross-platform shell with Bash syntax, smart completions and a POSIX mode (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/R4ZXRN3T/kryshell"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs')
optdepends=('carapace: argument completions for 1000+ commands'
            'starship: starship prompt (KRYSHELL_PROMPT=starship)')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
install=$pkgname.install
source=("$_pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/R4ZXRN3T/kryshell/$pkgver/LICENSE"
        "$_pkgname-$pkgver-README.md::https://raw.githubusercontent.com/R4ZXRN3T/kryshell/$pkgver/README.md")
source_x86_64=("$_pkgname-$pkgver-x86_64.zip::$url/releases/download/$pkgver/$_pkgname-$pkgver-Linux-x86_64.zip")
source_aarch64=("$_pkgname-$pkgver-aarch64.zip::$url/releases/download/$pkgver/$_pkgname-$pkgver-Linux-aarch64.zip")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            'ddfa5c6ecdd37ba37c1b227bc52cc314559ae545891a17504e32616ad3526bde')
sha256sums_x86_64=('9a7ae732fb6d501f23060214f5b27bada46badc9dbc941a7a6aa3906e0fe9b59')
sha256sums_aarch64=('a4716cf9b38d2e1dbd4bcbfe10254d2000280535d338218b3b57fff63a1e991f')

package() {
	install -Dm755 krsh -t "$pkgdir/usr/bin/"
	install -Dm644 "$_pkgname-$pkgver-README.md" "$pkgdir/usr/share/doc/$_pkgname/README.md"
	install -Dm644 "$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
