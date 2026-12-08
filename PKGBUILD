# Maintainer: Răzvan Cojocaru <razvanc@mailbox.org>

pkgname=gdbuspp-git
pkgver=4.0.r131.ge4bad6d
pkgrel=1
pkgdesc="glib2 D-Bus C++ interface"
arch=('x86_64')
url="https://codeberg.org/OpenVPN/gdbuspp"
license=('AGPL-3.0-only')
groups=()
depends=('glib2' 'python-xmltodict')
makedepends=('meson')
source=("$pkgname::git+https://codeberg.org/OpenVPN/gdbuspp.git")
sha256sums=('SKIP')
provides=("gdbuspp=${pkgver}")
conflicts=("gdbuspp")

# Upstream's scripts/get-git-ref yields "<branch>_<hash>" for untagged
# commits, which neither sorts as a pkgver nor satisfies pkg-config
# checks like 'gdbuspp >= 4'. Build a sortable VCS version instead:
# the major comes from meson.build's api_version, and the commit count
# is always taken from the v3 tag so it never resets when a new
# release is tagged (which would make pkgver go backwards).
_gitver() {
  local api
  api=$(sed -n "s/^api_version *= *'\([0-9]\+\)'.*/\1/p" meson.build)
  [[ -n $api ]] || { echo "could not read api_version from meson.build" >&2; return 1; }
  printf "%s.0.r%s.g%s" "$api" \
    "$(git rev-list --count v3..HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$pkgname"
  # Make meson (project version, gdbuspp.pc, version.hpp) agree with pkgver
  printf '#!/bin/sh\necho %s\n' "$(_gitver)" > scripts/get-git-ref
}

pkgver() {
  cd "$srcdir/$pkgname"
  _gitver
}

build() {
  cd "$srcdir/$pkgname"
  arch-meson build
  meson compile -C build
}

#
# Checks are disabled for now, because it is required that they
# run in the same D-Bus session as the originally logged-in user.
# That means that even running them with "sudo --user #<UID>"
# (like pikaur does) will cause them to fail in an irrelevant way.
#
# check() {
#   cd "$srcdir/$pkgname"
#   meson test -C build
# }

package() {
  cd "$srcdir/$pkgname/"
  meson install -C build --destdir "$pkgdir"
}
