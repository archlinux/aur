# Maintainer: serverjonas <https://github.com/serverjonas>
# Contributor: serverjonas <https://github.com/serverjonas>

pkgname=newshow-git
pkgver=0.1.0
pkgrel=1
pkgdesc='High-performance terminal video player in Rust (pure ANSI/Unicode output)'
arch=('x86_64' 'aarch64')
url='https://github.com/serverjonas/newshow'
license=('MIT')
groups=()
# Laufzeit-Abhängigkeiten:
# Das Projekt linkt FFmpeg dynamisch über pkg-config (ffmpeg-next 9.1 setzt
# FFmpeg >= 9.0 voraus, libavcodec 63). Dadurch ist das Binary ~0,7 MB groß
# statt ~26 MB, und FFmpeg wird beim Bauen nicht mehr aus dem Quellcode
# kompiliert (Build in ~30 s). Ältere FFmpeg-Versionen (8.x oder älter)
# scheitern schon beim Kompilieren von ffmpeg-next 9.1.
depends=('glibc' 'gcc-libs' 'ffmpeg')
makedepends=(
  'rust'         # Rust-Toolchain + cargo (Edition 2021)
  'clang'        # libclang für bindgen (ffmpeg-sys-next erzeugt die FFI-Bindings)
  'pkg-config'   # findet Header/Bibliotheken des System-FFmpeg
)
# Hinweis: Das ffmpeg-Paket liefert die benötigten Header mit; als Laufzeit-
# Abhängigkeit ist es beim Bauen ohnehin installiert.
checkdepends=()
# Kein check(): im Paket-Build werden keine Tests ausgeführt
# (separat: `cargo test --release`, dauert ohne FFmpeg-Build nur Sekunden).
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=('!lto')  # das Projekt definiert sein eigenes optimiertes Release-Profil (codegen-units=1)
install=
changelog=
source=("$pkgname::git+https://github.com/serverjonas/newshow.git")
noextract=()
validpgpkeys=()
sha256sums=('SKIP')

# Lizenzhinweis: Das Projekt selbst ist MIT (siehe LICENSE). FFmpeg steht unter
# LGPL 2.1+ und wird hier dynamisch gelinkt (keine statischen Link-Pflichten).

pkgver() {
  cd "$pkgname"
  # Noch keine Upstream-Tags -> 0.1.0.r<commits>.g<hash>
  printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  # Alle crates.io-Abhängigkeiten vorab holen, Cargo.lock bleibt maßgeblich.
  cargo fetch --locked
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # RUSTC_WRAPPER (z. B. sccache) bricht den Build (siehe README).
  env -u RUSTC_WRAPPER cargo build --release --frozen
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/show "$pkgdir/usr/bin/newshow"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
