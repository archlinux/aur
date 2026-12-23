# Maintainer: Edward Quintero (edwrdq)
pkgname=thundergopher
pkgver=0.2.0
pkgrel=1
pkgdesc='Keyboard-driven desktop email client (native Gio UI) with a draft-only MCP server'
arch=('x86_64' 'aarch64')
url='https://github.com/edwrdq/thundergopher'
license=('MIT')
# Run time: the linked libraries of the Gio UI binary (see ldd). Gio also
# dlopens libGLESv2 (libglvnd) and needs an EGL driver (optdepends below).
# xcb-xkb, libXrender, libXau, libXdmcp, libffi are pulled in transitively.
depends=(
  'glibc'
  'libglvnd'         # libEGL.so.1, dlopen'd libGLESv2.so
  'wayland'          # libwayland-client, -cursor, -egl
  'libxkbcommon'     # libxkbcommon.so
  'libxkbcommon-x11' # libxkbcommon-x11.so
  'libx11'           # libX11, libX11-xcb
  'libxcb'           # libxcb
  'libxcursor'       # libXcursor
  'libxfixes'        # libXfixes
)
# Build time: cgo headers and pkg-config files for Gio. vulkan-headers is not
# needed because the Vulkan backend is disabled with -tags novulkan.
makedepends=(
  'go'
  'gcc'
  'pkgconf'
  'libglvnd'
  'wayland'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libx11'
  'libxcursor'
  'libxfixes'
)
optdepends=(
  'mesa: EGL driver for Intel/AMD GPUs and software rendering'
  'nvidia-utils: EGL driver for NVIDIA GPUs'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/edwrdq/thundergopher/archive/refs/tags/v$pkgver.tar.gz"
        'thundergopher.desktop')
# SKIP (tarball only) is a placeholder until the v0.1.0 tag exists. After tagging, run
# `updpkgsums` in this directory (the .desktop hash is already set) (see README.md) and regenerate .SRCINFO.
# Do not submit to the AUR with SKIP for the tarball.
sha256sums=('448e587c54a14d4d9dff6ffad62ddae55ff0dd540fd734a2fcd083e5d35f6c96'
            'f74baf1739225a8afd9046ed74e350e1d590a92c6f83b7051ce2e0c5bd0c18f8')

prepare() {
  cd "$pkgname-$pkgver"
  mkdir -p build-out
  # Network is needed here (Go Packages guideline): fetch modules into the
  # module cache, checked against go.sum.
  go mod download -x
}

build() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw -ldflags=-linkmode=external -tags=novulkan"
  go build -o build-out/ ./cmd/thundergopher ./cmd/thundergopher-mcp
}

check() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw -ldflags=-linkmode=external -tags=novulkan"
  # Fast, display-free packages only.
  go test ./mail ./config ./providers ./core
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build-out/thundergopher     -t "$pkgdir/usr/bin/"
  install -Dm755 build-out/thundergopher-mcp -t "$pkgdir/usr/bin/"

  # Fail clearly if the licence files are missing from the tarball.
  local f
  for f in LICENSE THIRD_PARTY_LICENSES; do
    [[ -f $f ]] || { echo "ERROR: $f missing from the source tarball" >&2; return 1; }
    install -Dm644 "$f" "$pkgdir/usr/share/licenses/$pkgname/$f"
  done

  install -Dm644 "$srcdir/thundergopher.desktop" \
    "$pkgdir/usr/share/applications/thundergopher.desktop"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
