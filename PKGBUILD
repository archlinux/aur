# Maintainer: Janik Besendorf <janik at besendorf dot org>
# Assisted-by: Claude Opus 5.5

pkgname=cryptsetup-suspend
pkgver=0.1.2
pkgrel=1
pkgdesc='Wipe LUKS disk encryption keys on suspend and resume dm-crypt devices on wake'
arch=('x86_64' 'aarch64')
_repo=cryptsetup-suspend-arch
# Pin the source commit preceding this recipe, so the tag can include
# the checksum without changing the archive it authenticates.
_commit=501c8bddde0b925c9692d7eddf089ea8b8a3dadc
url="https://github.com/besendorf/$_repo"
license=('GPL-3.0-or-later AND GPL-2.0-or-later')
depends=(
  'bash'
  'coreutils'
  'cryptsetup'
  'glibc'
  'grep'
  'kbd'
  'kmod'
  'systemd'
  'util-linux'
)
backup=('etc/cryptsetup-suspend.conf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit/$pkgname-$pkgver.tar.gz")
sha256sums=('f8fb21bdbf6875b97d66b997d69701075aeead2f900e19a698e0f9b7e8312a1c')

_make() {
  # GitHub names commit archives by hash. Local make dist uses the version.
  if [[ -d "$srcdir/$_repo-$_commit" ]]; then
    cd "$srcdir/$_repo-$_commit"
  else
    cd "$srcdir/$_repo-$pkgver"
  fi
  make \
    PREFIX=/usr \
    SYSCONFDIR=/etc \
    LIBEXECDIR="/usr/lib/$pkgname" \
    SYSTEMDUTILDIR=/usr/lib/systemd \
    UNITDIR=/usr/lib/systemd/system \
    MANDIR=/usr/share/man \
    OPENVT=/usr/bin/openvt \
    "$@"
}

build() {
  _make
}

check() {
  _make check
}

package() {
  _make DESTDIR="$pkgdir" install
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md NOTICE
}
