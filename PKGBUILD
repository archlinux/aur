# Maintainer: Nota maintainers <https://github.com/lqy306>
pkgname=nota-md
pkgver=0.23.0unstable
pkgrel=1
pkgdesc='Local-first WYSIWYG Markdown editor with Lua extensions'
arch=('x86_64' 'aarch64')
url='https://github.com/Nota-MD/Nota'
license=('BSD')
depends=(
  'gtk3'
  'gtk4'
  'libsoup3'
  'webkit2gtk-4.1'
)
makedepends=(
  'librsvg'
  'nodejs'
  'npm'
  'patchelf'
  'pkgconf'
  'rust'
)
provides=('nota-md')
conflicts=('nota' 'nota-md-bin' 'nota-md-git')

_upstream_version='0.23.0-unstable'
_tag='v0.23.0-unstable'

source=(
  "nota-md-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
sha256sums=(
  'ab190de6271945eb4d7d2d1304cb875b75724e94e624ed0492abd165a29bb985'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)

build() {
  cd "Nota-${_upstream_version}"
  export CARGO_TARGET_DIR="${srcdir}/cargo-target"
  export npm_config_cache="${srcdir}/npm-cache"
  npm ci --no-audit --no-fund
  npm run app:build -- --bundles deb
}

package() {
  local data_tar deb
  deb=$(find "${srcdir}/cargo-target/release/bundle/deb" \
    -maxdepth 1 -type f -name '*.deb' -print -quit)
  [[ -n "$deb" ]] || {
    echo "Tauri did not create a Debian bundle" >&2
    return 1
  }

  data_tar=$(bsdtar -tf "$deb" | awk '/^data\.tar\./ { print; found = 1; exit } END { exit !found }') || {
    echo "The Debian bundle has no data.tar.* payload" >&2
    return 1
  }
  bsdtar -xf "$deb" -C "$srcdir" "$data_tar"
  bsdtar -xf "${srcdir}/${data_tar}" -C "$pkgdir"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
