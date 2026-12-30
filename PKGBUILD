# Maintainer: Felipe BF <fprgw32 at gmail dot com>

_name=shiba2
_desc='Simple, performant, and keyboard-centric Markdown browser'
pkgname="${_name}-git"
epoch=1
pkgver=2.0.0.alpha.4.r46.g017bf41
pkgrel=2
pkgdesc="${_desc} (development version)"
arch=('x86_64')
url="https://github.com/rhysd/Shiba"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}")
depends=('zstd' 'xdotool' 'libsoup3' 'cairo' 'glib2' 'gtk3' 'gdk-pixbuf2' 'webkit2gtk-4.1' 'hicolor-icon-theme')
makedepends=('git' 'cargo' 'nodejs' 'npm' 'gendesk')

source=("${_name}::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_name}"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  gendesk -f -n \
    --pkgname="${_name}" \
    --exec="/usr/bin/shiba" \
    --comment="${_desc}" \
    -o "$srcdir/${_name}.desktop" \
    "$srcdir/../PKGBUILD"

  cd "$srcdir/${_name}"
  sed -i 's|src/assets/index.html|ui/index.html|g' Makefile
  sed -i 's|cargo --build --release|cargo build --frozen --release --all-features|g' Makefile
}

build() {
  cd "${srcdir}/${_name}"
  
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export ZSTD_SYS_USE_PKG_CONFIG=1

  make release
}

package() {
  cd "${srcdir}"
  install -Dm644 "${_name}.desktop" -t "$pkgdir/usr/share/applications"

  cd "${_name}"

  install -Dm755 target/release/shiba -t "$pkgdir/usr/lib/${_name}"

  install -dm755 "$pkgdir/usr/bin"

  cat << EOF > "$pkgdir/usr/bin/shiba"
#!/bin/sh
export WEBKIT_DISABLE_DMABUF_RENDERER=1
exec /usr/lib/${_name}/shiba "\$@"
EOF
  chmod 755 "$pkgdir/usr/bin/shiba"

  for s in 32 64 128 256
  do
    install -Dm644 "assets/icon.iconset/icon_${s}x${s}.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/${_name}.png"
  done

  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${_name}"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

