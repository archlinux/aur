# Maintainer: Colin Keenan
#
# pdf2md for Arch Linux and its relatives, built from the newest commit on GitHub.
# In this folder:  makepkg -si

pkgname=pdf2md-git
pkgver=r600.9af13b6
pkgrel=1
pkgdesc="Turns a PDF textbook into Markdown: a file per chapter, formulas as LaTeX, contents, index and footnotes as links"
arch=('x86_64')
url="https://github.com/colinkeenan/pdf2md"
# pdf2md itself; the README's pictures of MIT OpenCourseWare's notes.
license=('GPL-3.0-or-later' 'CC-BY-NC-SA-4.0')
# qqc2-desktop-style is the look the app asks Qt Quick for (org.kde.desktop); without it the
# app runs with Qt's plain controls.
depends=('poppler' 'qt6-base' 'qt6-declarative' 'kirigami' 'qqc2-desktop-style' 'xdg-utils' 'gcc-libs' 'glibc')
makedepends=('git' 'cargo')
optdepends=('mdbun-git: to read the converted books'
            'tesseract: program code, table cells and words the models miss'
            'tesseract-data-eng: English for tesseract'
            'unzip: to convert an EPUB'
            'uv: to set up the models for books whose math is pictures and for scans (see the manual)'
            'python: for pdf2md-ocw-download, which fetches a course of MIT OpenCourseWare'
            'curl: for pdf2md-ocw-download')
provides=('pdf2md')
conflicts=('pdf2md')
# The app is Rust and C++ linked together; link-time optimization across the two breaks it.
options=('!lto')
source=("$pkgname::git+https://github.com/colinkeenan/pdf2md.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
}

package() {
  cd "$pkgname"
  install -Dm755 -t "$pkgdir/usr/bin" target/release/pdf2md-app target/release/pdf2md-cli
  install -Dm755 tools/ocw-download.py "$pkgdir/usr/bin/pdf2md-ocw-download"
  install -Dm644 app/pdf2md-app.desktop "$pkgdir/usr/share/applications/pdf2md-app.desktop"
  install -Dm644 app/pdf2md.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/pdf2md.svg"
  # The manual can be read with mdBun:  md /usr/share/doc/pdf2md-git/MANUAL.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md MANUAL.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/docs" docs/how-it-works.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/screenshots" screenshots/*
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/licenses/marker" licenses/marker/*
}
