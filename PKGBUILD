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
pkgver=2.0.30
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
sha256sums_x86_64=('7e4411b49dbf6d89a1dac104220e8fb6fd37c19b6d65397fbf16756db287db95')
sha256sums_aarch64=('4206a2e45693e1f7514729f451a1142b3881e929be551e41a5bcc9e9c9d23fea')

package() {
  install -Dm755 "${srcdir}/agent-host-${pkgver}-linux-${CARCH}" \
    "${pkgdir}/usr/bin/agent-host"

  ln -s agent-host "${pkgdir}/usr/bin/grok"
  ln -s agent-host "${pkgdir}/usr/bin/agent"

  # system-wide policy pins
  install -Dm644 "${srcdir}/requirements.toml" \
    "${pkgdir}/etc/grok/requirements.toml"
}