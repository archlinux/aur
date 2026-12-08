# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.56.1
pkgrel=1
pkgdesc="A command-line tool for Stripe"
arch=("x86_64" "aarch64")
url="https://stripe.com/docs/stripe-cli"
license=("Apache-2.0")
depends=("ca-certificates")
optdepends=(
  "git: Git configuration and editor integration"
  "less: preferred interactive documentation pager"
  "xdg-utils: opening browser-based login and dashboard URLs"
)
provides=("stripe" "stripe-cli")
conflicts=("stripe-cli")
source_x86_64=("https://github.com/stripe/stripe-cli/releases/download/v$pkgver/stripe_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("https://github.com/stripe/stripe-cli/releases/download/v$pkgver/stripe_${pkgver}_linux_arm64.tar.gz")
b2sums_x86_64=('642250ad7efdaffe6488600d375e47eb1fc0dba901c7114c6dc74a7825e997d483300d9ca383fee1a631f7d7ac0d9af2f4aff9625dd5d226a1b1a625457eaea0')
b2sums_aarch64=('18dcd4858309d977b701769ba24d9f339532f906b967bc1471a4fcab20a7178610f965d96b678b757c07694fcf7232cb7b832aa776535f50843a4042ebd08b49')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
