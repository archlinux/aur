# Maintainer: Nota maintainers <https://github.com/lqy306>
pkgname=nota-md
pkgver=0.19.4beta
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

_upstream_version='0.19.4-beta'
_tag='v0.19.4-beta'

source=(
  "nota-md-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
sha256sums=(
  '78c7c0a182b7de53e93e5d7dcd20ac4668d488bf49faf83bd8444065af1f7d91'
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
  local deb
  deb=$(find "${srcdir}/cargo-target/release/bundle/deb" \
    -maxdepth 1 -type f -name '*.deb' -print -quit)
  [[ -n "$deb" ]] || {
    echo "Tauri did not create a Debian bundle" >&2
    return 1
  }

  bsdtar -xf "$deb" -C "$srcdir" data.tar.gz
  bsdtar -xf "${srcdir}/data.tar.gz" -C "$pkgdir"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
