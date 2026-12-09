# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=quark-share-loop-downloader-goquark
pkgver=1.2.7
pkgrel=1
pkgdesc='Loop-download Quark share links by saving each folder with goquark, then deleting the cloud copy'
arch=('any')
url='https://aur.archlinux.org/packages/quark-share-loop-downloader-goquark'
license=('0BSD')
depends=('python' 'python-requests')
optdepends=('goquark-git: the goquark CLI whose login/session and downloader are reused')
source=(
  'quark_share_loop.py'
  'test_quark_share_loop.py'
  'README.md'
  'LICENSE'
)
sha512sums=(
  '6f3ccb86d492c7237c1b15efeaf8e361817f048891fcc5cbb5f8987272e8f09c211235423621634d383f8895ed57413abec2866ebb0de491c1fa9c257675738b'
  'f031205df082f1781a5e4cb3be6735508e8b603af689c5fbe0c7cb5c9e24f4d4b9b7f806997563fd0b913367f14941b2c333ef1ce033c6636934ba48630f5e8e'
  '313c280a04ad48f3e1eda1e4aa7c9eb5475c971e8f80a058c62c5d739131ab43ec190aa93cefcfbe2899f96f91a220b14e59b3a50fa7e359f768625a41933b93'
  'a33658d9271e5c537ccd41bf540b463ad2a5eca4a060c80486ff42a736f0aa042d10436e7177c34d792177cb11285243dee1f31c4df54fb0bfaabbc306406930'
)

package() {
  install -Dm755 "$srcdir/quark_share_loop.py" \
    "$pkgdir/usr/lib/$pkgname/quark_share_loop.py"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/quark_share_loop.py" \
    "$pkgdir/usr/bin/quark-share-loop-downloader-goquark"

  install -Dm644 "$srcdir/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/test_quark_share_loop.py" \
    "$pkgdir/usr/share/doc/$pkgname/test_quark_share_loop.py"
  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
