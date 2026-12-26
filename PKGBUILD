# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=dissent-git
_pkgname="${pkgname%-git}"
_fqpn=so.libdb.${_pkgname}
pkgver=0.0.50.r1.7512602
pkgrel=1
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
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=('git+https://github.com/diamondburned/dissent')
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  printf "%s" "$(git describe --long --tags --exclude 'nightly' | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g')"
}

prepare() {
  cd "${_pkgname}"
  sed -i "s/so.libdb.Dissent/so.libdb.Dissent.Devel/" "${srcdir}/${_pkgname}/nix/${_fqpn}.desktop"

  mkdir -p build

  export GOPATH="${srcdir}"
  export GOFLAGS="-modcacherw"
  go mod download
}

build() {
  cd "${_pkgname}"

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
  cd "${_pkgname}"

  install -Dm755 "build/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
  install -Dm644 "nix/${_fqpn}.desktop" "${pkgdir}/usr/share/applications/${_fqpn}.desktop"
  install -Dm644 "nix/${_fqpn}.service" "${pkgdir}/usr/share/dbus-1/services/${_fqpn}.service"
  install -Dm644 "${_fqpn}.metainfo.xml" "${pkgdir}/usr/share/metainfo/${_fqpn}.metainfo.xml"

  cp -dr internal/icons/hicolor/ "${pkgdir}/usr/share/icons/"
  cp -dr internal/icons/scalable/ "${pkgdir}/usr/share/icons/hicolor/"
  cp -dr internal/icons/symbolic/ "${pkgdir}/usr/share/icons/hicolor/"
}
