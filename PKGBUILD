# Maintainer: rellit <https://github.com/rellit>
#
# Quelle des AUR-Pakets franko: baut ein Release aus den Quellen.
# .github/workflows/publish.yml veröffentlicht es nach jedem Release mit packaging/aur/publish.sh,
# das pkgver, pkgrel und die Prüfsumme setzt. Änderungen am Paket hier, nicht im AUR.

pkgname=franko
pkgver=0.13.0
pkgrel=1
pkgdesc='Lean, fast IMAP mail client'
arch=('x86_64' 'aarch64')
url='https://franko-mail.org/'
_repo='https://github.com/rellit/franko'
# Franko ist MIT; die Lizenzen der einkompilierten Crates stehen im Dialog „Über Franko“.
license=('MIT')
# Gelinkt sind nur glibc, libgcc und fontconfig; X11, Wayland, xkbcommon, D-Bus (Schlüsselbund)
# und Vulkan lädt das Programm zur Laufzeit. Wie bei franko-bin.
depends=(
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
makedepends=('cargo')
optdepends=(
  'vulkan-icd-loader: GPU rendering (software rendering otherwise)'
  'gnome-keyring: store passwords in a keyring (or another Secret Service such as KWallet)'
  'hunspell: spell checking'
  'hunspell-de: German dictionary for spell checking'
  'hunspell-en_us: English dictionary for spell checking'
)
# Das Release-Profil entfernt die Symboltabelle selbst; die LTO-Schalter von makepkg träfen den
# C-Code, den der Bau mitübersetzt (SQLite, ring).
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$_repo/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('43d40d43978ea40895af6228f5c466e5d9bc9c526800367a756e6850d602d5db')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Das Archiv hat keine Git-Historie; „Über Franko“ nennt stattdessen den Tag.
  export FRANKO_COMMIT="v$pkgver"
  cargo build --frozen --release -p franko-app
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen -p franko-core
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/franko "$pkgdir/usr/bin/franko"
  install -Dm644 -t "$pkgdir/usr/share/applications" packaging/linux/franko.desktop
  install -Dm644 -t "$pkgdir/usr/share/metainfo" packaging/linux/org.franko_mail.Franko.metainfo.xml
  local icon
  for icon in packaging/icons/hicolor/*/apps/franko.*; do
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/${icon#packaging/icons/}"
  done
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
