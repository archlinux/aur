# Maintainer: Solomon Choina <shlomochoina@gmail.com>
_pkgbase=birb
pkgbase=birb-hg
pkgname=("$_pkgbase-hg" "$_pkgbase-docs-hg")
pkgver=129.2b0d8ae984dc
pkgrel=1
pkgdesc="GObject helper library used by the Pidgin 3 stack"
arch=('i686' 'x86_64' 'armv7h')
url="https://keep.imfreedom.org/birb/birb/"
license=('LGPL-2.1-or-later')
depends=('glib2' 'pango')
makedepends=('mercurial' 'meson' 'help2man' 'vala' 'gi-docgen' 'gobject-introspection' 'glib2-devel')
source=("hg+https://keep.imfreedom.org/birb/birb#branch=default")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgbase"

  hg identify -ni | awk 'BEGIN{OFS=".";} {print $2,$1}'
}

_pick() {
  local p="$1" f d; shift
  for f; do
    d="$srcdir/$p/${f#$pkgdir/}"
    mkdir -p "$(dirname "$d")"
    mv "$f" "$d"
    rmdir -p --ignore-fail-on-non-empty "$(dirname "$f")"
  done
}

build() {
  arch-meson birb build
  ninja -C build
  vapigen --library birb --pkg gio-2.0 --pkg pango \
    --directory "$srcdir" \
    "$srcdir/build/birb/Birb-1.0.gir"
  printf 'gio-2.0\npango\n' > "$srcdir/birb.deps"
}

package_birb-hg() {
  depends+=()
  provides=(birb)
  conflicts=(birb)
  DESTDIR="$pkgdir" ninja -C build install
  install -Dm644 "$srcdir/birb.vapi" "$pkgdir/usr/share/vala/vapi/birb.vapi"
  install -Dm644 "$srcdir/birb.deps" "$pkgdir/usr/share/vala/vapi/birb.deps"
 cd $pkgdir
 _pick docs usr/share/doc
}

package_birb-docs-hg() {
  pkgdesc+=" (documentation)"
  depends=()
  mv docs/* "$pkgdir"


}
