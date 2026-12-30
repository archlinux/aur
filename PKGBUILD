# Maintainer: securenqwerty <203150557+securenqwerty@users.noreply.github.com>
pkgname=tinytc-git
pkgver=0.1.1.r0.g0000000
pkgrel=1
pkgdesc="System-wide typing autocorrect, wrong-layout switcher, and offline voice dictation for Linux (git)"
arch=('x86_64' 'aarch64')
url="https://github.com/securenqwerty/TinyTypeCorrect"
license=('MIT' 'Apache-2.0' 'LicenseRef-ru_RU')
provides=('tinytc' 'tinytc-bin' 'tinytypecorrect')
conflicts=('tinytc' 'tinytc-bin' 'tinytypecorrect')
backup=('etc/tinytc/config.toml')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'dbus' 'gtk4' 'libadwaita')
makedepends=('cargo' 'rust' 'pkgconf' 'git')
optdepends=(
  'pipewire: PipeWire audio capture for voice dictation (pw-record)'
  'alsa-utils: ALSA fallback audio capture for voice dictation (arecord)'
  'curl: HTTP access for the LLM model and TinyASR model download'
  'gzip: unpack downloaded TinyASR models'
  'hunspell: Hunspell correction model'
  'hunspell-en_us: English Hunspell dictionary'
  'hunspell-ru: Russian Hunspell dictionary'
)
source=("tinytc::git+https://github.com/securenqwerty/TinyTypeCorrect.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/tinytc"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/tinytc"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo build --release
}

check() {
  cd "$srcdir/tinytc"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo test --release
}

package() {
  cd "$srcdir/tinytc"
  install -Dm755 "$srcdir/target/release/tinytc" "$pkgdir/usr/bin/tinytc"
  install -Dm755 "$srcdir/target/release/tinytc-gui" "$pkgdir/usr/bin/tinytc-gui"
  install -Dm644 packaging/tinytc-gui.desktop "$pkgdir/usr/share/applications/tinytc-gui.desktop"
  install -Dm644 packaging/tinytc.service "$pkgdir/usr/lib/systemd/user/tinytc.service"
  install -Dm644 packaging/99-tinytc.rules "$pkgdir/usr/lib/udev/rules.d/99-tinytc.rules"
  install -Dm644 config/default.toml "$pkgdir/etc/tinytc/config.toml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/tinytypecorrect/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 data/NOTICE.ru_RU.txt "$pkgdir/usr/share/licenses/$pkgname/NOTICE.ru_RU.txt"
}
