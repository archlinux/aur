# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.56.3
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
b2sums_x86_64=('00ea83343ad9da528fe96ab85b397faef0233c16d6ee430d30802f1219f0b63c4322e51cc28532d1ce0179d5e75ca4b058acc45071d64ccf1e86ff753bbaa9f8')
b2sums_aarch64=('2c215efa5cb7cdf6dd3324c382ec25007e07e0c0daf90c6b61ef5bede5a762da9fe7703682087dcba47909b87f37dd3f412fef5dc2d9483f6f174963e25cc797')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
