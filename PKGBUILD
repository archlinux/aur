# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.55.20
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
b2sums_x86_64=('d9bf9f5a7d2764da236af80d6b45a16f221aeeb06d133bf0cad50e421a751ed0ab3d2c604e7237a9591fd37a3f5cea36b3d5d8e87485d7ae38d81df1ed5e767f')
b2sums_aarch64=('6c4685f38020e81269eda809aee729976df2aa6d3f9215346620c73cf7bef5310803858ea37984ece95dedfc065a42c28c3c181790a70d6a54ee48cc3b78c4c8')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
