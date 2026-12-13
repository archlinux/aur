# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgbase=curto-serif
pkgname=(ttf-curto-serif otf-curto-serif woff2-curto-serif)
pkgver=1.001
pkgrel=1
pkgdesc="Contemporary high-contrast serif typeface (static, variable, TTF/OTF/WOFF2)"
arch=('any')
url="https://github.com/dqev/curto"
license=('OFL-1.1')
# The finalized CurtoSerif-1.001.zip exists only on the main branch — the
# v1.001 GitHub release is flagged pre-release and ships a differently built
# CurtoSerif-1.001-beta.zip. Pin the artifact to the commit that published it.
_commit=dc4119f1e8af93cec51654140023944efd668c5e
source=("curto-serif-$pkgver.zip::https://github.com/dqev/curto/raw/$_commit/releases/CurtoSerif-$pkgver.zip"
  "OFL-$pkgver::https://github.com/dqev/curto/raw/$_commit/OFL.txt")
sha256sums=('400a963861843ffe42ea3fb48b033262f1ece29a17de1cb524067a936a6cc09f'
            '2bf601b908459a90ce17b2438296197e08db73b0578169ef60d03a22fe95dd39')

package_ttf-curto-serif() {
  pkgdesc="Contemporary high-contrast serif typeface (static and variable TTFs)"
  cd "$srcdir"

  # Static TTFs at the top level, the two wght-variable fonts in a
  # subdirectory of the fontconfig-scanned tree.
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" \
    "CurtoSerif-$pkgver"/fonts/ttf/*.ttf
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname/variable" \
    "CurtoSerif-$pkgver"/fonts/variable/*.ttf

  install -Dm644 "OFL-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_otf-curto-serif() {
  pkgdesc="Contemporary high-contrast serif typeface (static OTFs)"
  cd "$srcdir"

  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" \
    "CurtoSerif-$pkgver"/fonts/otf/*.otf

  install -Dm644 "OFL-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_woff2-curto-serif() {
  pkgdesc="Contemporary high-contrast serif typeface (WOFF2 webfonts)"
  cd "$srcdir"

  # Static and variable webfonts, for CSS @font-face usage.
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" \
    "CurtoSerif-$pkgver"/fonts/webfonts/*.woff2

  install -Dm644 "OFL-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
