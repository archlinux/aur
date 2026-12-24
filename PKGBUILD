# Maintainer: Nikos Toutountzoglou <nikos dot toutou at protonmail dot com>

pkgname=iptvnator
pkgver=0.26.0
pkgrel=2
pkgdesc='Cross-platform IPTV player application with multiple features, such as support of m3u and m3u8 playlists, favorites, TV guide, TV archive/catchup and more'
arch=('x86_64')
url='https://github.com/4gray/iptvnator'
license=('MIT')
depends=(
  'cairo'
  'libgcc'
  'libstdc++'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libsoup3'
  'webkit2gtk-4.1'
  'openssl'
  'pango'
  'sqlite'
  'mpv'
)
makedepends=(
  'corepack'
  'git'
  'libxcrypt-compat'
  'nodejs-lts-krypton'
  'pnpm'
  'python'
)
optdepends=('ffmpeg: audio and video libraries'
            'vlc: media player')
provides=('iptvnator')
conflicts=('iptvnator-git')
options=(!emptydirs)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0feb0048ed5a90b471b527b35544be07cddc63f5377a68232db27f959bea343e')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  # Restrict Electron Builder to Arch Linux packaging.
  sed -i '/^    "linux": {/,/^    },/ { /^        "target": \[/,/^        \],/c\
        "target": [{"target": "pacman", "arch": ["x64"]}],
  }' electron-builder.json
  # Avoid nested pnpm/Corepack invocation.
  sed -i 's|pnpm nx run web:build:pwa|./node_modules/.bin/nx run web:build:pwa|' apps/web/project.json
  export PATH="$srcdir/corepack-shims:$PATH"
  mkdir -p "$srcdir/corepack-shims"
  export COREPACK_ENABLE_DOWNLOAD_PROMPT=0
  corepack enable --install-directory "$srcdir/corepack-shims"

  pnpm install --frozen-lockfile
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export PATH="$srcdir/corepack-shims:$PATH"
  mkdir -p "$srcdir/corepack-shims"
  corepack enable --install-directory "$srcdir/corepack-shims"
  pnpm run make:app
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  local pacpkg
  pacpkg=$(find dist/executables -maxdepth 1 -type f -name '*.pacman' | head -n1)

  if [[ -z "$pacpkg" ]]; then
    echo "Could not find generated pacman package in dist/executables" >&2
    return 1
  fi

  bsdtar \
    --exclude '.BUILDINFO' \
    --exclude '.INSTALL' \
    --exclude '.MTREE' \
    --exclude '.PKGINFO' \
    -xpf "$pacpkg" -C "$pkgdir"

  install -d "$pkgdir/usr/bin"
  ln -sf /opt/IPTVnator/iptvnator "$pkgdir/usr/bin/iptvnator"
}
