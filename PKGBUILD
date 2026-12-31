# Maintainer: securenqwerty <203150557+securenqwerty@users.noreply.github.com>
pkgname=tinytc-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="System-wide typing autocorrect, wrong-layout switcher, and offline voice dictation for Linux (pre-built binary)"
arch=('x86_64')
url="https://github.com/securenqwerty/TinyTypeCorrect"
license=('MIT' 'Apache-2.0' 'LicenseRef-ru_RU')
provides=('tinytypecorrect')
conflicts=('tinytypecorrect' 'tinytc-git')
replaces=('tinytypecorrect')
backup=('etc/tinytc/config.toml')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'dbus' 'gtk4' 'libadwaita')
optdepends=(
  'pipewire: PipeWire audio capture for voice dictation (pw-record)'
  'alsa-utils: ALSA fallback audio capture for voice dictation (arecord)'
  'curl: HTTP access for the LLM model and TinyASR model download'
  'gzip: unpack downloaded TinyASR models'
  'hunspell: Hunspell correction model'
  'hunspell-en_us: English Hunspell dictionary'
  'hunspell-ru: Russian Hunspell dictionary'
)
source=("tinytypecorrect-$pkgver-1-x86_64.pkg.tar.zst::https://github.com/securenqwerty/TinyTypeCorrect/releases/download/v$pkgver/tinytypecorrect-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('4f9540dcea5ddad2a37e7ba3142b1cb007c4e86fea64164e5f5432b322f97844')

package() {
  cp -a "$srcdir/usr" "$srcdir/etc" "$pkgdir/"
}
