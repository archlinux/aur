# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.55.16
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
b2sums_x86_64=('ba2e00ea0086a7660147f9892e5957b5aaa6f254975c7cc119975940889fbe01bfd8b1821de887496b53406ccd61f552b26dccb1a013afc7d7303e325ecba5d5')
b2sums_aarch64=('197a83d8896be803ab5f714dc81b5ca2a89c7f2b7230cde5a29a1c05fa0813c61afb494a8e7bb8514fc81636aecadc7746f225d93d97578bc858f0b7a79884ee')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
