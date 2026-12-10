# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.56.2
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
b2sums_x86_64=('c47662e6ceffab28a60b60968c4cc5a40e659f4357340a33c9c1e14ec47452f4edb54370e25cbfde3360fd0d7d209d7bf488115c0cbf37af68661d861830e680')
b2sums_aarch64=('5d56abe4dc0511bb81e3de8da3b86fe16efd279e251536762967458cf5d35ac92fa7d5e1788d3321b3741ad2cc7b6165ff01acec00b150e12bb8f1ecf4fe4881')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
