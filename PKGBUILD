# Maintainer: securenqwerty <203150557+securenqwerty@users.noreply.github.com>
pkgname=tinytc
pkgver=0.1.0
pkgrel=1
pkgdesc="System-wide typing autocorrect, wrong-layout switcher, and offline voice dictation for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/securenqwerty/TinyTypeCorrect"
license=('MIT' 'Apache-2.0' 'LicenseRef-ru_RU')
provides=('tinytypecorrect')
conflicts=('tinytypecorrect')
replaces=('tinytypecorrect')
backup=('etc/tinytc/config.toml')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'dbus' 'gtk4' 'libadwaita')
makedepends=('cargo' 'rust' 'pkgconf')
optdepends=(
  'pipewire: PipeWire audio capture for voice dictation (pw-record)'
  'alsa-utils: ALSA fallback audio capture for voice dictation (arecord)'
  'curl: HTTP access for the LLM model and TinyASR model download'
  'gzip: unpack downloaded TinyASR models'
  'hunspell: Hunspell correction model'
  'hunspell-en_us: English Hunspell dictionary'
  'hunspell-ru: Russian Hunspell dictionary'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/securenqwerty/TinyTypeCorrect/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('58e1e86a0eabe574de3e3cdc9d0d83b7840236cc81dc26113d7c49c3f0911ea5')

build() {
  cd "TinyTypeCorrect-$pkgver"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo build --release
}

check() {
  cd "TinyTypeCorrect-$pkgver"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo test --release
}

package() {
  cd "TinyTypeCorrect-$pkgver"
  install -Dm755 "$srcdir/target/release/tinytc" "$pkgdir/usr/bin/tinytc"
  install -Dm755 "$srcdir/target/release/tinytc-gui" "$pkgdir/usr/bin/tinytc-gui"
  install -Dm644 packaging/tinytc-gui.desktop "$pkgdir/usr/share/applications/tinytc-gui.desktop"
  install -Dm644 packaging/tinytc.service "$pkgdir/usr/lib/systemd/user/tinytc.service"
  install -Dm644 packaging/99-tinytc.rules "$pkgdir/usr/lib/udev/rules.d/99-tinytc.rules"
  install -Dm644 config/default.toml "$pkgdir/etc/tinytc/config.toml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 vendor/tinyasr/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.tinyasr"
  install -Dm644 data/LICENSE.dbus "$pkgdir/usr/share/licenses/$pkgname/LICENSE.dbus"
  install -Dm644 data/LICENSE.fst "$pkgdir/usr/share/licenses/$pkgname/LICENSE.fst"
  install -Dm644 data/LICENSE.levenshtein_automata "$pkgdir/usr/share/licenses/$pkgname/LICENSE.levenshtein_automata"
  install -Dm644 data/LICENSE.ru_RU "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ru_RU"
  install -Dm644 data/LICENSE.frequencywords \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.frequencywords"
}
