# Maintainer: croaky-fx <217624563+croaky-fx@users.noreply.github.com>

pkgname=oxiclean-bin
pkgver=1.12.0
pkgrel=1
pkgdesc="Fast Cross-Distribution Linux System Cleaner (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/croaky-fx/oxiclean"
license=('MIT')
provides=("oxiclean=$pkgver")
conflicts=('oxiclean')
# the release binary is already stripped, and stripping would change its bytes
options=('!strip' '!debug')

_raw="https://raw.githubusercontent.com/croaky-fx/oxiclean/v$pkgver"
_release="$url/releases/download/v$pkgver"
source=("LICENSE-$pkgver::$_raw/LICENSE"
        "README-$pkgver.md::$_raw/README.md")
source_x86_64=("oxiclean-$pkgver-x86_64::$_release/oxiclean-x86_64-linux-musl")
source_aarch64=("oxiclean-$pkgver-aarch64::$_release/oxiclean-aarch64-linux-musl")

sha256sums=('bfcb68eabc91027d92fed7d1a2c84d53a0e8a6fee9a509efecc370eaa259e96e'
            '7cc3b71b1422cb8022db8b3d2818c5640325853766c62e2990448fb5e55c1fd7')
sha256sums_x86_64=('42c3c8ec14f8d316d535a1974f2c314355af104e3c7c5150b86b50d5134e444f')
sha256sums_aarch64=('1fc7a4d37bc414ed996de0713fba268cff00293442a15cbb1ca791327ac9f23f')

package() {
  install -Dm755 "$srcdir/oxiclean-$pkgver-$CARCH" "$pkgdir/usr/bin/oxiclean"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
