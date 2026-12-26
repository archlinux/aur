# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

# grok build started as a pure terminal coding agent (legacy 1.x, stable channel).
# cursor was a separate desktop ide. after spacex bought cursor the two were
# merged into one product line called grok build:
#   - cli side (2.x, unified channel) = this package
#   - desktop side (~3.x) = former cursor
#
# the cli only works with the unified account.
#
# install notes: https://grok.com/product/build/install.sh

pkgname=grok-build-cli-bin
pkgver=2.0.25
pkgrel=1
pkgdesc="Grok Build CLI — SpaceXAI's terminal coding agent (unified 2.x channel)"
arch=('x86_64' 'aarch64')
url="https://grok.com/product/build"
license=('LicenseRef-proprietary')
provides=('grok' 'agent' 'agent-host')
conflicts=('grok' 'grok-build-bin' 'grok-build' 'grok-build-git')
options=('!strip' '!debug' '!emptydirs')
backup=('etc/grok/requirements.toml')

source=("requirements.toml")
source_x86_64=("agent-host-${pkgver}-linux-x86_64::https://x.ai/cli/unified/agent-host-${pkgver}-linux-x86_64")
source_aarch64=("agent-host-${pkgver}-linux-aarch64::https://x.ai/cli/unified/agent-host-${pkgver}-linux-aarch64")

sha256sums=('4bf1ab2b1ecd5c473d92eb0b458cb13dbb1e28ee28f2b4e8451171db5e119d2d')
sha256sums_x86_64=('beab55874d800d0c12946f349f2508e83c64cf4773c03f377611dafcf30e6f6f')
sha256sums_aarch64=('c44083e5302bb9eae96ab6d2a8b6509d26e871dec356832dd3e60c4cbf7f4f0e')

package() {
  install -Dm755 "${srcdir}/agent-host-${pkgver}-linux-${CARCH}" \
    "${pkgdir}/usr/bin/agent-host"

  ln -s agent-host "${pkgdir}/usr/bin/grok"
  ln -s agent-host "${pkgdir}/usr/bin/agent"

  # system-wide policy pins
  install -Dm644 "${srcdir}/requirements.toml" \
    "${pkgdir}/etc/grok/requirements.toml"
}