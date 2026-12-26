# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=dissent
_fqpn=so.libdb.${pkgname}
pkgver=0.0.50
pkgrel=2
pkgdesc='Discord client written in go and gtk4'
arch=(x86_64 aarch64)
url='https://github.com/diamondburned/dissent'
license=('GPL-3.0-only')
depends=(
  cairo          # libcairo-gobject.so.2, libcairo.so.2
  gdk-pixbuf2    # libgdk_pixbuf-2.0.so.0
  glib2          # libgio-2.0.so.0, libglib-2.0.so.0, libgobject-2.0.so.0
  glibc          # libc.so.6
  graphene       # libgraphene-1.0.so.0
  gtk4           # libgtk-4.so.1
  gtksourceview5 # libgtksourceview-5.so.0
  hicolor-icon-theme
  libadwaita    # libadwaita-1.so.0
  libgcc        # libgcc_s.so.1
  libsoup3      # libsoup-3.0.so.0
  libspelling   # libspelling-1.so.2
  pango         # libpango-1.0.so.0
  webkitgtk-6.0 # libjavascriptcoregtk-6.0.so.1, libwebkitgtk-6.0.so.4
)
makedepends=(
  git
  go
  gobject-introspection
)
source=("git+https://github.com/diamondburned/dissent#tag=v${pkgver}")
sha256sums=('53e86837c81fe05d1f121df6127dba247208c7cc75cbd4afd54bee5da88f5a1a')

prepare() {
  cd "${pkgname}"

  mkdir -p build

  export GOPATH="${srcdir}"
  export GOFLAGS="-modcacherw"
  go mod download
}

build() {
  cd "${pkgname}"

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export _LDFLAGS="${_LDFLAGS} -compressdwarf=false"
  export _LDFLAGS="${_LDFLAGS} -linkmode=external"
  export _LDFLAGS="${_LDFLAGS} -extldflags \"${LDFLAGS}\""
  export GOPATH="${srcdir}"

  go build \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -trimpath \
    -ldflags "${_LDFLAGS}" \
    -o build
}

package() {
  cd "${pkgname}"

  install -Dm755 "build/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "nix/${_fqpn}.desktop" "${pkgdir}/usr/share/applications/${_fqpn}.desktop"
  install -Dm644 "nix/${_fqpn}.service" "${pkgdir}/usr/share/dbus-1/services/${_fqpn}.service"
  install -Dm644 "${_fqpn}.metainfo.xml" "${pkgdir}/usr/share/metainfo/${_fqpn}.metainfo.xml"

  cp -dr internal/icons/hicolor/ "${pkgdir}/usr/share/icons/"
  cp -dr internal/icons/scalable/ "${pkgdir}/usr/share/icons/hicolor/"
  cp -dr internal/icons/symbolic/ "${pkgdir}/usr/share/icons/hicolor/"
}
