# Maintainer: hosua <joshortiga777@gmail.com>
pkgname=terraprism-bin
_pkgname=terraprism
pkgver=0.15.0
pkgrel=1
pkgdesc="Terminal UI for viewing Terraform and OpenTofu plans (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/CaptShanks/terraprism"
license=('AGPL-3.0-or-later')
depends=('glibc')
optdepends=('terraform: plan, apply and state modes'
            'opentofu: plan, apply and state modes with tofu')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Releases ship bare binaries with no LICENSE or README, so those come from the tag.
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/CaptShanks/terraprism/v$pkgver/LICENSE"
        "README-$pkgver.md::https://raw.githubusercontent.com/CaptShanks/terraprism/v$pkgver/README.md")
source_x86_64=("$_pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/$_pkgname-linux-amd64")
source_aarch64=("$_pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/$_pkgname-linux-arm64")
sha256sums=('483c367582e27b72d71f8e73efe26a2aaca5932435a94e651be4d541ffdf4d75'
            '832a75e5740bd5090287e0e67c35a0983fc15c19d963fe5a94908250577460c5')
sha256sums_x86_64=('9944b95eb382ca126b07646d999e64270fa152772223c4675692aefa211925fd')
sha256sums_aarch64=('712c182d0e739bbb8e60a50e56c3ef305383dc28554d1b6b99f820b4ffbc7788')
options=('!strip' '!debug')

package() {
    install -Dm755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
