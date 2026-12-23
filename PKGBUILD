# Maintainer: Bingusfan360 <bingusfan360@proton.me>

pkgname=moss-term
pkgver=0.5.0
pkgrel=1
pkgdesc="Pure-MOSS TrueColor Linux TUI suite (mosstop, mossfm, mossgfx, moss-term) with Braille and half-block graphics"
arch=('x86_64')
url="https://gitlab.com/Bingusfan360/moss-term"
license=('AGPL-3.0-or-later')
depends=('glibc' 'bash')
makedepends=('moss-language>=0.5.0' 'gcc')
options=('!debug')
source=("$url/-/archive/v${pkgver}/moss-term-v${pkgver}.tar.gz")
sha256sums=('5244d0801242814711b3454637d3121416d786217e640b1f5728cca40a40c323')

build() {
  cd "moss-term-v${pkgver}"
  mkdir -p build
  MOSS_ALLOW_FS=1 moss-lang build --target c --release src/mosstop.moss -o build/mosstop.elf
  MOSS_ALLOW_FS=1 moss-lang build --target c --release src/mossfm.moss -o build/mossfm.elf
  MOSS_ALLOW_FS=1 moss-lang build --target c --release src/mossgfx.moss -o build/mossgfx.elf
  MOSS_ALLOW_FS=1 moss-lang build --target c --release src/moss_term_hub.moss -o build/moss-term-hub.elf
}

package() {
  cd "moss-term-v${pkgver}"
  install -Dm755 build/mosstop.elf "$pkgdir/usr/lib/moss-term/mosstop.elf"
  install -Dm755 build/mossfm.elf "$pkgdir/usr/lib/moss-term/mossfm.elf"
  install -Dm755 build/mossgfx.elf "$pkgdir/usr/lib/moss-term/mossgfx.elf"
  install -Dm755 build/moss-term-hub.elf "$pkgdir/usr/lib/moss-term/moss-term-hub.elf"

  install -d "$pkgdir/usr/bin"
  for app in mosstop mossfm mossgfx; do
    cat > "$pkgdir/usr/bin/${app}" <<WRAP
#!/usr/bin/env bash
export MOSS_ALLOW_FS=1
exec /usr/lib/moss-term/${app}.elf "\$@"
WRAP
    chmod 755 "$pkgdir/usr/bin/${app}"
  done

  cat > "$pkgdir/usr/bin/moss-term" <<'WRAP'
#!/usr/bin/env bash
export MOSS_ALLOW_FS=1
cmd="${1:-}"
case "${cmd}" in
  top|mosstop) shift; exec /usr/lib/moss-term/mosstop.elf "$@" ;;
  fm|mossfm) shift; exec /usr/lib/moss-term/mossfm.elf "$@" ;;
  gfx|mossgfx) shift; exec /usr/lib/moss-term/mossgfx.elf "$@" ;;
  *) exec /usr/lib/moss-term/moss-term-hub.elf "$@" ;;
esac
WRAP
  chmod 755 "$pkgdir/usr/bin/moss-term"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
