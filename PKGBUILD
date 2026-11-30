# Maintainer: AlphaJack <alphajack at tuta dot io>
# Contributor: Jonny Stoten <jonny@jonnystoten.com>

pkgname="stripe-cli-bin"
pkgver=1.55.17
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
b2sums_x86_64=('553dc5501e3cb2c0ab2b85360e135129226b8a5db34c76bb342999338bde878a29d345a47d384b753846e503a59754186a3029ebf44280b32f020c57e7633aea')
b2sums_aarch64=('3bb3626c5097baf47fbbc7a650940e51dcbde0a1925f311be116ffabbce8a56b903f72cdfe3cd21c2bcf999451610a651984fe87288e05a67b7ea289ece7e06f')

package() {
 install -D -m 0755 "stripe" "$pkgdir/usr/bin/stripe"
}
