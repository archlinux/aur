# Maintainer: novica <nnovica@gmail.com>

pkgname=nutriterm
pkgver=1.0.2 # renovate: datasource=github-releases depName=Nutriterm/nutriterm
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

sha512sums=('5b69d0c3cf3a426c0fac7583b141fd2b8ef6ea8add60c99bc881d0a94722544f8b77b308ac3957c0104080009efb69b4ce850038aec24e28411f8ddd598e6fd2')
