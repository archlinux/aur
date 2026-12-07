# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=quark-share-loop-downloader-goquark
pkgver=1.2.0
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
sha512sums=('bb7cf2e96c0cf00c27e0473796570a512daf7d3e2c08150b91372ef902be0e16d4deba27e63a1a2f4790577af93dfbf838dcf6648d057f6dab0bfcd21a31d55c'
            '2db4c0aa9d0ae39212a57786c4e251e1f6e68b61f93b0542d73f261fcbe6746778365fb7222e7b3fcd87772c5721918ee63385945bddb9795b9e8b694443ef31'
            '313c280a04ad48f3e1eda1e4aa7c9eb5475c971e8f80a058c62c5d739131ab43ec190aa93cefcfbe2899f96f91a220b14e59b3a50fa7e359f768625a41933b93'
            'a33658d9271e5c537ccd41bf540b463ad2a5eca4a060c80486ff42a736f0aa042d10436e7177c34d792177cb11285243dee1f31c4df54fb0bfaabbc306406930')

check() {
  cd "$srcdir"
  python3 -m unittest -q test_quark_share_loop
}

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
