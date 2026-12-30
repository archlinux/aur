# Maintainer: Lazerbeak12345 on GitHub (contact me on mastodon)
# Previous maintainer: gardenapple <mailbox@appl.garden>

pkgname=chromium-extension-adnauseam
pkgver=3.29.6
_pkgver="$pkgver"
pkgrel=1
epoch=1
pkgdesc='An ad-blocker which silently simulates clicks on each blocked ad, confusing trackers'
arch=('any')
url='https://adnauseam.io'
license=('GPL-3.0-only')
optdepends=("chromium: open-source web browser from Google"
            "google-chrome: Google's freeware web browser"
            "brave-bin: Popular fork of chromium"
            "brave-origin-bin: Popular fork of chromium, without some features"
            "brave-nightly-bin: Popular fork of chromium (nightly release)"
            "brave-origin-nightly-bin: Popular fork of chromium, without some features (nightly release)"
            "brave-beta-bin: Popular fork of chromium (beta release)"
            "brave-origin-beta-bin: Popular fork of chromium, without some features (beta release)")
install=$pkgname.install
source=("https://github.com/dhowe/AdNauseam/releases/download/v$_pkgver/adnauseam-v$pkgver.chromium.zip")

package() {
   mkdir -p "$pkgdir/usr/share/$pkgname"
   cp -dr --no-preserve=ownership $srcdir/adnauseam.chromium/* "$pkgdir/usr/share/$pkgname/"
}
sha256sums=('a8aa9c2ffa9ea20cfd78bb8af5c09c92783e01f3dc305195663d6ea1ecf32b7b')
b2sums=('49437c3549f6f4b86c7ab0b79e8bc9c33ca01fb1dc371714f514c439d168da60d7ad33127a2537d9aea96e5f6378f7c7737b59a03187ff20d1cff439e2974142')
