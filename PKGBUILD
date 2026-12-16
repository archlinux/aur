# Maintainer: lostmason <lostmason at tutamail dot com>
# Based on the official Arch Linux package for Anki, see its PKGBUILD for credits:
# https://gitlab.archlinux.org/archlinux/packaging/packages/anki

pkgname=anki-fsrs7
pkgver=26.11b1+fsrs7.build.124
pkgrel=1
pkgdesc="Unofficial Anki fork with the experimental FSRS-7 and RWKV scheduling algorithms"
arch=('x86_64')
url="https://github.com/JSchoreels/anki"
# The bundled RWKV model weights are not covered by the AGPL, see WEIGHTS-NOTICE.md
license=('AGPL-3.0-or-later' 'LicenseRef-RWKV-weights')
depends=(
  'glibc'
  'libgcc'
  'python'
  'python-aiohttp'
  'python-beautifulsoup4'
  'python-decorator'
  'python-distro'
  'python-flask'
  'python-jsonschema'
  'python-markdown'
  'python-packaging'
  'python-protobuf'
  'python-pyqt6'
  'python-pyqt6-webengine'
  'python-pysocks'
  'python-requests'
  'python-send2trash'
  'python-typing_extensions'
  'python-urllib3'
  'python-waitress'
  'python-yarl'
  'qt6-multimedia' # plugin loaded at runtime for voice recording
  'qt6-svg'        # plugin loaded at runtime for SVG icon rendering
  'sqlite'
  'zstd'
)
makedepends=(
  'cargo'
  'git'
  'ninja'
  'nodejs'
  'protobuf'
  'python-installer'
  'python-wheel'
  'rsync'
  'uv'
  'yarn'
)
optdepends=(
  'lame: record sound'
  'mpv: play sound. preferred over mplayer'
  'mplayer: play sound'
  'texlive-meta: render LaTeX in cards'
  'python-orjson: faster DB operations'
  'python-truststore: use the system certificate store'
)
provides=("anki=${pkgver%%+*}")
conflicts=('anki')
source=(
  "$pkgname::git+$url.git#tag=$pkgver"
  # .gitmodules points to JSchoreels/anki-core-i18n, whose branches lack the pinned commit
  "git+https://github.com/ankitects/anki-core-i18n.git"
  "git+https://github.com/ankitects/anki-desktop-ftl.git"
  "no-update.patch"
  "strip-formatter-deps.patch"
  "strip-type-checking-deps.patch"
  "no-corepack.patch"
  "fix-d3-transition.patch"
)
sha256sums=('ec4ba68b3e31d300a214ca16910e07877a60f12c2e50ae777da106d36f8388c5'
            'SKIP'
            'SKIP'
            'f54355dec10ec971b75068a17aaeb7b292dd423609fff3461b9d59079f538c79'
            '7728d73173f5774fefdc051cd35b194dc4e5188e0a66159b164da4047473c2e3'
            'f61cad57453745bb5a230f50ff080e102683fe2ddd165098298c76e0dd42a602'
            '612d2e58bb90c4b8e58948cb96bda565c4381b80eff5968d570778118deb79d7'
            '6d2c9b2374a8c66f229ed2ff73a10df18bf1f823ac24914d9796a9da3e94a9ff')

prepare() {
  cd "$pkgname"
  patch -Np1 < ../no-update.patch
  patch -Np1 < ../strip-formatter-deps.patch
  patch -Np1 < ../strip-type-checking-deps.patch
  patch -Np1 < ../no-corepack.patch
  patch -Np1 < ../fix-d3-transition.patch

  git submodule init ftl/core-repo ftl/qt-repo
  git config submodule.ftl/core-repo.url "$srcdir/anki-core-i18n"
  git config submodule.ftl/qt-repo.url "$srcdir/anki-desktop-ftl"
  git -c protocol.file.allow=always submodule update ftl/core-repo ftl/qt-repo

  # With rustup, don't download the exact toolchain pinned in rust-toolchain.toml
  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  cargo fetch --locked --target host-tuple

  rm yarn.lock # Lock-file not compatible with system yarn

  # Build requires these
  yarn install --immutable --modules-folder out/node_modules --ignore-scripts
  ln -s out/node_modules ./
  python -m venv --system-site-packages --without-pip out/pyenv/
}

build() {
  cd "$pkgname"
  # Necessary for LTO + Rust crate "ring", see
  # https://gitlab.archlinux.org/archlinux/packaging/packages/pacman/-/issues/20
  # https://github.com/briansmith/ring/issues/1444
  export CFLAGS+=' -ffat-lto-objects'

  # Use local binaries instead of downloading them
  export PYTHON_BINARY=/usr/bin/python
  export PROTOC_BINARY=/usr/bin/protoc
  export NODE_BINARY=/usr/bin/node
  export YARN_BINARY=/usr/bin/yarn
  export UV_BINARY=/usr/bin/uv
  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"

  export RELEASE=2       # Optimized build
  export OFFLINE_BUILD=1 # Do not download anything, disables git checks
  export CARGO_TARGET_DIR=$PWD/out/rust
  # The full release tag, which .version lacks; used by "Check for Updates"
  export ANKI_ARTIFACT_VERSION=$pkgver

  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  export ZSTD_SYS_USE_PKG_CONFIG=1
  cargo build -p runner --release --frozen
  ./out/rust/release/runner build -- wheels -v
}

package() {
  cd "$pkgname"
  local file
  for file in out/wheels/*.whl; do
    python -m installer --destdir="$pkgdir" "$file"
  done

  # The aqt wheel holds the model weights twice (~90 MB each), only aqt/ is read
  local site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
  rm -r "$pkgdir$site_packages/_aqt/rwkv_inference"
  ln -s ../aqt/rwkv_inference "$pkgdir$site_packages/_aqt/rwkv_inference"

  local template="qt/installer/linux-template/{{ cookiecutter.format }}/{{ cookiecutter.app_name }}"
  install -vDm644 -t "$pkgdir/usr/share/applications" "$template/anki.desktop"
  install -vDm644 -t "$pkgdir/usr/share/pixmaps" "$template"/anki.{png,xpm}
  install -vDm644 -t "$pkgdir/usr/share/man/man1" "$template/anki.1"
  install -vDm644 -t "$pkgdir/usr/share/mime/packages" "$template/anki.xml"

  install -vDm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE qt/aqt/rwkv_inference/WEIGHTS-NOTICE.md
}
