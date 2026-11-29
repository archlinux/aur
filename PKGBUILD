# Maintainer: Manuel Wiesinger <m {you know what belongs here} mmap {and here} at>
# Contributor: Daniel Peukert <daniel@peukert.cc>
# Contributor: Jakob Gahde <j5lx@fmail.co.uk>

_projectname='ppxlib'
pkgname="ocaml-$_projectname"
pkgver='0.39.0'
pkgrel='1'
epoch='1'
pkgdesc='Utilities for working with Jane Street AST constructs'
arch=('x86_64' 'aarch64')
url="https://github.com/ocaml-ppx/$_projectname"
license=('MIT')
depends=(
    'glibc'
    'ocaml-base>=0.15.0'
    'ocaml-cmdliner>=1.3.0'
    'ocaml-compiler-libs-repackaged>=0.11.0'
    'ocaml-ppx_derivers>=1.0.0'
    'ocaml-sexplib0>=0.15.0'
    'ocaml-yojson'
    'ocaml>=4.10.0'
    'zstd'
)
makedepends=('dune>=3.8.0')
#checkdepens=('ocaml-cinaps')
options=('!strip')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
b2sums=('1719c5f6266d46aba36f2dd92d6bd9d16961ec85d108ce577b833e3ee0ef2ded71ca132b4caeb670ea5ef913fb50ce51bea6c940783188a1a67ae8ec02644433'
        '4cf15c42b407b0aaabae83c587fbd1bad451bf7bbe5a179852adea8f287c577c0fc9f576f19953438ddbd6f7c02b41c7631ddfc9aa8e52e601bd765dd66c34b5')

_sourcedirectory="$_projectname-$pkgver"

build()
{
	cd "$srcdir/$_sourcedirectory/"
	dune build --release --verbose
}

# Fails because of a circular dependency on this package by ppx_jane and ocaml-cinaps
# check() {
# 	cd "$srcdir/$_sourcedirectory/"
# 	dune runtest --release --verbose
# }

package()
{
	cd "$srcdir/$_sourcedirectory/"
	DESTDIR="$pkgdir" dune install \
	       --prefix '/usr' \
	       --libdir '/usr/lib/ocaml' \
	       --docdir '/usr/share/doc/ocaml' \
	       --mandir '/usr/share/man' \
	       --release \
	       --verbose

	install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
	ln -sf "/usr/share/doc/ocaml/$_projectname/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/MIT"
}
