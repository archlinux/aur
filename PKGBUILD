# Maintainer: gnoooo

pkgname=typst-ide
pkgver=1.11.0
pkgrel=1
pkgdesc="A modern IDE for Typst"
arch=('x86_64')
url="https://github.com/gnoooo/typst-ide"
license=('GPL-3.0-or-later')

depends=(
  'cairo'
  'desktop-file-utils'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'libsoup3'
  'pango'
  'webkit2gtk-4.1'
)

makedepends=(
  'cargo'
  'lld'
  'nodejs'
  'npm'
  'pkg-config'
)
options=('!strip')

source=("${url}/archive/v${pkgver}.tar.gz" "typst-ide.desktop")

# Verify against the SHA256SUMS published with the GitHub release.
# The tarball sum must be recomputed after each new tag.
sha256sums=('6bea877d6b621b189c0a99d774305f8715caab75db3b9eddc955e408e1773849'
            'a573be47547e1b93a90027cfa4f9cb6f7a4c0689ffe978d4464fc8f1ecaed5d9')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  export CARGO_HOME="${srcdir}/cargo-home"

  cd frontend
  npm ci
  npm run build
  cd ..

  export CFLAGS="${CFLAGS/-flto=auto}"
  export RUSTFLAGS="${RUSTFLAGS:-} -C linker=cc -C link-arg=-Wl,--no-as-needed -C link-arg=-fuse-ld=lld"

  # --locked honore le Cargo.lock audite, une crate transitive
  # neuve ne doit pas se compiler sans verification.
  cargo build --release --locked -p typst-ide-app
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm755 "target/release/typst-ide" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "$srcdir/typst-ide.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 "crates/app/icons/32x32.png" "${pkgdir}/usr/share/icons/hicolor/32x32/apps/${pkgname}.png"
  install -Dm644 "crates/app/icons/128x128.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${pkgname}.png"
  install -Dm644 "crates/app/icons/128x128@2x.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${pkgname}.png"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "THIRD_PARTY_NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
