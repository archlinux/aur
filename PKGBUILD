# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.56.0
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
b2sums_x86_64=('f435157a2d50216a39311a9bbe9e3f327172fe42588dd4737938ffb7cec49bc0f3f43a780fdb47b20a4891edc4e749a5f9f97a99409221086f992a093ad9b853')
b2sums_aarch64=('f3df38bfd12534d588e8cceb2e16f690c934ba4634d8411a32c264e958e4b973cda4a1df2298e6fc291508b4ea73124af3ee2c1cab9d349f3f3c1fd542b99fa8')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
