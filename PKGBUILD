# Maintainer: Lazerbeak12345 on GitHub (contact me on mastodon)
# Previous maintainer: gardenapple <mailbox@appl.garden>

pkgname=chromium-extension-adnauseam
pkgver=3.29.4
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
source=("https://github.com/dhowe/AdNauseam/releases/download/v$_pkgver/adnauseam-$pkgver.chromium.zip")

package() {
   mkdir -p "$pkgdir/usr/share/$pkgname"
   cp -dr --no-preserve=ownership $srcdir/adnauseam.chromium/* "$pkgdir/usr/share/$pkgname/"
}
sha256sums=('03bf3529f133311d86edc03af6efb61f2d3393a529216d9cba756c5f3fcb50f6')
b2sums=('08218e57c618d03430298861c353217f36a24ef3c5c63f8d62aa04eab0be1fd1f51f69a1ba8ebe42b0018085e5a5f7aa7181f0642b3c317eec33490ee1eb59d4')
