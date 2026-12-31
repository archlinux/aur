# Maintainer: novica <nnovica@gmail.com>

pkgname=nutriterm
pkgver=1.0.1 # renovate: datasource=github-releases depName=Nutriterm/nutriterm
pkgrel=1
pkgdesc="A terminal-based TUI calorie and nutrition tracker"
url="https://github.com/Nutriterm/nutriterm"
arch=('x86_64' 'aarch64')
license=('AGPL-3.0-only')
depends=(
    libgcc
    glibc
)
conflicts=('nutriterm-bin')
optdepends=()
makedepends=('rust')
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Nutriterm/nutriterm/archive/v${pkgver}.tar.gz")

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    cargo fetch --locked
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  cargo build --release --locked --bin nutriterm
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm755 target/release/nutriterm "${pkgdir}/usr/bin/nutriterm"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    LICENSE LICENSE-APACHE LICENSING.md NOTICE THIRD_PARTY_NOTICES.md
}

sha512sums=('8449b5bd4411d5cd615531756f78d64ed8bf80e79daccc2ad329ecc4bcef36049899d2839ee5bf26b358758297258e67a1ab1fb55040e95533e236c4140bde01')
