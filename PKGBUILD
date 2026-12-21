# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=ai-drop-git
_pkgname=ai-drop
pkgver=0.1.r77.g6e48510
pkgrel=1
pkgdesc='Drop misbehaving AI crawlers fast with eBPF/XDP'
arch=('x86_64' 'aarch64')
url='https://rocketgit.com/user/catalinux/ai-drop'
license=('AGPL-3.0-or-later')
depends=('glibc' 'libbpf' 'libxdp')
makedepends=('git' 'clang' 'linux-api-headers' 'pkgconf')
optdepends=('xdp-tools: inspect/unload attached XDP programs'
            'bpf: bpftool for inspecting the ai-drop BPF maps')
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=('etc/ai-drop.conf')
source=("$_pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf '0.1.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  # Arch keeps ELF objects (incl. BPF) out of /usr/share.
  sed -i 's|/usr/share/ai-drop/ai-drop-kern.o|/usr/lib/ai-drop/ai-drop-kern.o|' ai-drop.c
  # Let us pass extra flags to the BPF compile (prefix map for reproducibility).
  sed -i 's|clang -O2 -g -target bpf|clang -O2 -g -target bpf $(BPF_CFLAGS)|' Makefile.in
}

build() {
  cd "$_pkgname"
  ./configure
  # The Makefile only reads CFLAGS (appended to via +=), so fold LDFLAGS in.
  # Skip the 'docs' target: it needs TeX Live + ImageMagick to build a PDF.
  CFLAGS="$CFLAGS $LDFLAGS" \
  BPF_CFLAGS="-ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname" \
    make ai-drop-kern.o ai-drop ai-drop-dump
}

package() {
  cd "$_pkgname"
  # Upstream's 'make install' runs 'systemctl daemon-reload'; install by hand.
  install -Dm755 ai-drop ai-drop-dump -t "$pkgdir/usr/bin/"
  install -Dm644 ai-drop-kern.o -t "$pkgdir/usr/lib/ai-drop/"
  install -Dm644 ai-drop.conf.sample "$pkgdir/etc/ai-drop.conf"
  install -Dm644 ai-drop.conf.sample -t "$pkgdir/usr/share/doc/$_pkgname/"
  install -Dm644 ai-drop.service -t "$pkgdir/usr/lib/systemd/system/"
  # State dir (saved block lists); the daemon runs as root.
  install -dm700 "$pkgdir/var/lib/ai-drop"
  install -Dm644 README TODO Authors.txt -t "$pkgdir/usr/share/doc/$_pkgname/"
}
