# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.56.4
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
b2sums_x86_64=('5904cb9a0b4e4cf218d4ad0552f168f2ed958fd48b7187d6dac6081feeedd4b0767ab5ae159d110372bf5221a5202b87d1bfdb16782bfad8a51583e838bcadd7')
b2sums_aarch64=('8979f2d2710801ba28b15ccc9b02aeed4679c3a8a4fc5c1d81a49670cf17cfdc203f94cf5a83cc622d301ba6c8edfb9e370993631d2ffbc3ca160072a8e05947')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
