# Maintainer: Davide Carnemolla <herbrant@protonmail.com>

pkgname=jasmin-compiler-bin
pkgver=2026.09.1
pkgrel=1
pkgdesc="Compiler for the Jasmin language for high-assurance and high-speed cryptography"
arch=('x86_64')
url="https://github.com/jasmin-lang/jasmin"
# PPL 1.2 is bundled privately (Arch ships PPL 2.0, upstream links libppl.so.14)
license=('MIT' 'GPL-3.0-or-later')

depends=(
  'ocaml'
  'gmp'
  'mpfr'
  'libstdc++'
  'libgcc'
)

makedepends=('binutils' 'tar' 'patchelf')

# Upstream ships fully stripped binaries: skip strip/debug package generation
options=('!strip' '!debug')

# Debian packages
_pkgname="jasmin-compiler"

# Debian package versions
_debdist="trixie"
_jasmin_debver="${pkgver}-1+${_debdist}"
_apron_debver="0.9.15-1+${_debdist}"
_ppl_debver="1.2-8.1+b3"

# Private library dir for the bundled PPL 1.2
_libdir="/usr/lib/${pkgname}"

source=(
  "${_pkgname}_${_jasmin_debver}_amd64.deb::https://repo.formosa-crypto.org/debian/pool/main/j/${_pkgname}/${_pkgname}_${_jasmin_debver}_amd64.deb"
  "libapron_${_apron_debver}_amd64.deb::https://repo.formosa-crypto.org/debian/pool/main/a/apron/libapron_${_apron_debver}_amd64.deb"
  "libppl14_${_ppl_debver}_amd64.deb::https://deb.debian.org/debian/pool/main/p/ppl/libppl14_${_ppl_debver}_amd64.deb"
)

sha256sums=('f2fdfc8119eeec2ade28dc47eb93837cdebd5a7e7fa3776ff120ab8d93e36f24' '3705a1761c289e690d0d9d408d10e0302da2f0d96fdbc7690db5eb27479e59f9'
            'f7c283369344c785d72461af070e6762d80254ca018d1ba0ae54d735a11581f7')

package() {
  cd "$srcdir"

  # Extract Jasmin compiler
  ar x "${_pkgname}_${_jasmin_debver}_amd64.deb"
  for f in data.tar.*; do
    [ -f "$f" ] && tar -xf "$f" -C "$pkgdir"
  done

  # Extract Apron libraries
  ar x "libapron_${_apron_debver}_amd64.deb"
  for f in data.tar.*; do
    [ -f "$f" ] && tar -xf "$f" -C "$pkgdir"
  done

  # Shared libraries must be executable
  chmod 755 "$pkgdir"/usr/lib/*.so

  # Bundle PPL 1.2 (libppl.so.14) privately and point libap_ppl.so at it
  mkdir -p "$srcdir/ppl"
  rm -f data.tar.*
  ar x "libppl14_${_ppl_debver}_amd64.deb"
  for f in data.tar.*; do
    [ -f "$f" ] && tar -xf "$f" -C "$srcdir/ppl"
  done
  install -dm755 "$pkgdir$_libdir"
  cp -a "$srcdir"/ppl/usr/lib/x86_64-linux-gnu/libppl.so.14* "$pkgdir$_libdir/"
  chmod 755 "$pkgdir$_libdir"/libppl.so.14.*
  patchelf --set-rpath "$_libdir" "$pkgdir/usr/lib/libap_ppl.so"
  install -Dm644 "$srcdir/ppl/usr/share/doc/libppl14/copyright" \
    "$pkgdir/usr/share/licenses/$pkgname/PPL-copyright"

  # Remove Debian-specific changelog files
  rm -f "$pkgdir"/usr/share/doc/*/changelog.Debian* \
        "$pkgdir"/usr/share/doc/*/changelog.gz

  # Upstream ships an empty debian/copyright, the real license lives in /usr/doc
  install -Dm644 "$pkgdir/usr/doc/jasmin/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # Move docs out of the non-standard /usr/doc
  install -Dm644 "$pkgdir/usr/doc/jasmin/README.md" \
    "$pkgdir/usr/share/doc/$_pkgname/README.md"
  rm -rf "$pkgdir/usr/doc"
  rm -f "$pkgdir/usr/share/doc/$_pkgname/copyright" \
        "$pkgdir/usr/share/doc/libapron/copyright"
  rmdir --ignore-fail-on-non-empty "$pkgdir/usr/share/doc/libapron"
}
