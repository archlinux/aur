# Maintainer: hosua <joshortiga777@gmail.com>
pkgname=terraprism-bin
_pkgname=terraprism
pkgver=0.14.0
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
            'd7318027df7d7f2622ca37ddde1195657969c645af7d728d495b367e757f1228')
sha256sums_x86_64=('a9815b1a20c14603d4e6eac9464d92490666b2cb7bb8d0921e93e57023c0761c')
sha256sums_aarch64=('6abd2ef1ca54a3c6b992bb3a548013d9db9509c321a414a6eecffbe458dfeb1b')
options=('!strip' '!debug')

package() {
    install -Dm755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/README-$pkgver.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
