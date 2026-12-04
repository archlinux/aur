# Maintainer: chenpi11

pkgname=systemd-kerneld-git
pkgver=0.1.0.r1.g638a160
pkgrel=1
pkgdesc='Kernel state and lifecycle daemon with a varlink interface and kernelctl client'
arch=('x86_64' 'aarch64')
url='https://github.com/system-alphabet/systemd-kerneld'
license=('GPL-2.0-or-later')
depends=('systemd')
makedepends=('git' 'libxslt' 'docbook-xsl')
optdepends=('polkit: authenticate through pkexec when kernelctl is not run as root')
provides=('systemd-kerneld')
conflicts=('systemd-kerneld')
backup=('etc/systemd/kerneld.conf')

# The project pins Zig 0.14.1; newer compilers do not build its vendored
# dependencies.  Fetch the exact toolchain instead of using the system zig.
_zig_ver=0.14.1
_yazap_ver=0.6.3
_ansi_ver=0.1.0

source=(
  "$pkgname::git+https://github.com/system-alphabet/systemd-kerneld.git#branch=main"
  "yazap-${_yazap_ver}.tar.gz::https://github.com/PrajwalCH/yazap/archive/refs/tags/v${_yazap_ver}.tar.gz"
  "ansi-term-${_ansi_ver}.tar.gz::https://github.com/ziglibs/ansi-term/archive/refs/tags/v${_ansi_ver}.tar.gz"
)
source_x86_64=(
  "zig-${_zig_ver}-x86_64-linux.tar.xz::https://ziglang.org/download/${_zig_ver}/zig-x86_64-linux-${_zig_ver}.tar.xz"
)
source_aarch64=(
  "zig-${_zig_ver}-aarch64-linux.tar.xz::https://ziglang.org/download/${_zig_ver}/zig-aarch64-linux-${_zig_ver}.tar.xz"
)

sha256sums=(
  'SKIP'
  'e20f1eec660356eea1eb562bc96d26b1e776aafb95eeb725ae4e1d5fde9fddf6'
  '389651e7f10ef4668ba6ca33d1b2df0a319ece675fbd958da2a0bc7819ade63e'
)
sha256sums_x86_64=('24aeeec8af16c381934a6cd7d95c807a8cb2cf7df9fa40d359aa884195c4716c')
sha256sums_aarch64=('f7a654acc967864f7a050ddacfaa778c7504a0eca8d2b678839c21eea47c992b')

pkgver() {
  cd "$pkgname"

  local tag ver count rev
  rev=$(git rev-parse --short=7 HEAD)

  if tag=$(git describe --tags --abbrev=0 2>/dev/null); then
    ver=${tag#v}
    count=$(git rev-list --count "${tag}..HEAD" 2>/dev/null || echo 0)
    if (( count > 0 )); then
      printf '%s.r%s.g%s' "$ver" "$count" "$rev"
    else
      printf '%s' "$ver"
    fi
  else
    ver=$(sed -n 's/.*\.version = "\([^"]*\)".*/\1/p' build.zig.zon | head -n1)
    count=$(git rev-list --count HEAD)
    printf '%s.r%s.g%s' "${ver:-0}" "$count" "$rev"
  fi
}

prepare() {
  cd "$pkgname"

  # Zig's package manager names cache entries after the .hash values in
  # build.zig.zon.  Pre-seeding them from the checksummed tarballs lets the
  # build run without network access.
  local cache="$srcdir/zig-cache"
  local yazap_hash ansi_hash
  yazap_hash=$(sed -n 's/.*\.hash = "\(yazap-[^"]*\)".*/\1/p' build.zig.zon | head -n1)
  ansi_hash=$(sed -n 's/.*\.hash = "\(ansi_term-[^"]*\)".*/\1/p' build.zig.zon | head -n1)

  if [[ -z $yazap_hash || -z $ansi_hash ]]; then
    error 'Unable to read dependency hashes from build.zig.zon'
    return 1
  fi

  mkdir -p "$cache/p"
  rm -rf "$cache/p/$yazap_hash" "$cache/p/$ansi_hash"
  cp -a "$srcdir/yazap-${_yazap_ver}" "$cache/p/$yazap_hash"
  cp -a "$srcdir/ansi_term-${_ansi_ver}" "$cache/p/$ansi_hash"
}

build() {
  cd "$pkgname"

  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-cache"
  export ZIG_LOCAL_CACHE_DIR="$srcdir/zig-cache-local"

  local zig="$srcdir/zig-${CARCH}-linux-${_zig_ver}/zig"
  "$zig" build -Doptimize=ReleaseFast -Dcpu=baseline

  make -C man LANGUAGES='zh_CN'
}

package() {
  cd "$pkgname"

  install -Dm755 zig-out/bin/systemd-kerneld "$pkgdir/usr/lib/systemd/systemd-kerneld"
  install -Dm755 zig-out/bin/kernelctl "$pkgdir/usr/bin/kernelctl"

  install -Dm644 conf/systemd-kerneld.service \
    "$pkgdir/usr/lib/systemd/system/systemd-kerneld.service"
  install -Dm644 conf/systemd-kerneld.socket \
    "$pkgdir/usr/lib/systemd/system/systemd-kerneld.socket"
  install -Dm644 conf/kerneld.conf "$pkgdir/etc/systemd/kerneld.conf"

  make -C man DESTDIR="$pkgdir" PREFIX=/usr LANGUAGES='zh_CN' install

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 INSTALL.md "$pkgdir/usr/share/doc/$pkgname/INSTALL.md"
}
