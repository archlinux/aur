# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.57.0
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
b2sums_x86_64=('a7618d58ac9186aff2679b3d9c774786f57adf0023236a92c1469b03d933b68c2500b8df625b85e18bf1914d27253b0ff16bab153f6109f7908e9b4bc2d5371f')
b2sums_aarch64=('38ab506db33e70cb3e38ecd9e6f624c5bf268eaf87211c0055775c00fab42252e7cb85d7fcdc855e956740c7c6c0df5d44e90479d8d39f87bea8288ef900969b')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
