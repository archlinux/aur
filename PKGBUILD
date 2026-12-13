# Maintainer: Augusto Elesbão <aelesbao@gmail.com>
pkgname=crit.md-bin
pkgver=0.25.1
pkgrel=1
pkgdesc="Review agent plans, diffs, and web apps in the browser"
arch=("x86_64" "aarch64")
url="https://github.com/tomasz-tomczyk/crit"
license=("MIT")
depends=("git")
depends_x86_64=("glibc")
optdepends=("xdg-utils: open reviews in the default browser")
provides=("crit.md=$pkgver")
conflicts=("crit.md" "crit" "crit-bin" "crit-git")
options=("!strip" "!debug")

source=(
  "crit-$pkgver-LICENSE::https://raw.githubusercontent.com/tomasz-tomczyk/crit/v$pkgver/LICENSE"
  "crit-$pkgver-README.md::https://raw.githubusercontent.com/tomasz-tomczyk/crit/v$pkgver/README.md"
)
source_x86_64=("crit-$pkgver-linux-amd64::$url/releases/download/v$pkgver/crit-linux-amd64")
source_aarch64=("crit-$pkgver-linux-arm64::$url/releases/download/v$pkgver/crit-linux-arm64")
noextract=("crit-$pkgver-linux-amd64" "crit-$pkgver-linux-arm64")

sha256sums=('2cf35fdedf349b666381d909b857baf5641314024edf7064e16d553c59f67345'
            '0cbb934762fe2bfc1f067110161799c1de3f1a010a2447b89bba0bf23959cc91')
sha256sums_x86_64=('6dd709c99ede6d832b0f554649aa6f6643530f4d3f36755f14a7ec2e75bc41b0')
sha256sums_aarch64=('99a3f4a675bbf9627a046a63c680e6cda2b4eda535be6f1f30646c986923d5d4')

package() {
  case "$CARCH" in
    x86_64) install -Dm755 "crit-$pkgver-linux-amd64" "$pkgdir/usr/bin/crit" ;;
    aarch64) install -Dm755 "crit-$pkgver-linux-arm64" "$pkgdir/usr/bin/crit" ;;
  esac
  install -Dm644 "crit-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "crit-$pkgver-README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
