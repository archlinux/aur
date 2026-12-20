# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=3ufpsync-git
pkgver=r3.56eec83
pkgrel=1
pkgdesc="Reuse 3uTools' AirFair registration sync service to permasign delisted iOS apps"
arch=('any')
url="https://github.com/khanhduytran0/3uFPSync"
license=('MIT')
makedepends=('git')
depends=('python' 'python-requests' 'python-pymobiledevice3')
source=("$pkgname::git+$url" '3ufpsync' '0001-read-the-test-ipa-from-the-user-data-directory.patch')
sha256sums=('SKIP'
            '5a459f747c01089142b89ca068b6256943a6b425e1c73a783ced2ecb86d5669e'
            '68b01f76022d854a92745a852c4419b29074ad0fa1c9e6a15f61066a6a009b39')

pkgver() {
  cd "$pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

# The pre-personalized test IPA under apps/ is a third-party app binary, so it is
# not redistributed; /usr/share is package-owned anyway, so the patch points
# run.py's final install step at the user data directory where it belongs.
prepare() {
  cd "$pkgname"
  patch -Np1 -i "$srcdir/0001-read-the-test-ipa-from-the-user-data-directory.patch"
}

package() {
  cd "$pkgname"
  install -d "$pkgdir/usr/share/$pkgname"
  install -m644 run.py requirements.txt README.md "$pkgdir/usr/share/$pkgname/"
  install -Dm755 "$srcdir/3ufpsync" "$pkgdir/usr/bin/3ufpsync"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
