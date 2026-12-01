# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>

pkgname=claude-cage-git
pkgver=0.2.3.r69.g65745e8
pkgrel=1
pkgdesc='Isolated Claude development workspace with a persistent Linux virtual machine'
arch=('x86_64')
url='https://github.com/Lee-xeo/Claude-Cage'
license=('MIT' 'Apache-2.0' 'BSD-2-Clause' 'BSD-3-Clause' 'GPL-3.0-only' 'ISC' 'MPL-2.0')
depends=('ca-certificates' 'cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'iproute2' 'json-glib' 'openssh' 'pango' 'systemd' 'webkit2gtk-4.1')
makedepends=('curl' 'git' 'go>=1.26.10' 'imagemagick' 'nodejs>=22.13' 'npm' 'python' 'uv')
optdepends=(
  'qemu-system-x86: run local virtual machines'
  'qemu-img: manage local virtual disks'
  'edk2-ovmf: UEFI firmware for local virtual machines'
  'git: share host Git repositories with guests'
  'libnotify: desktop notifications'
  'noto-fonts-cjk: CJK fallback fonts'
  'zenity: native file dialogs'
  'kdialog: native file dialogs on KDE'
)
provides=("claude-cage=$pkgver")
conflicts=('claude-cage')
options=('!debug')
source=("git+${url}.git" 'arch-build.patch')
sha256sums=('SKIP' 'd2adda9ac8ebe08dd031ce6d95a5d0c332efe6ba7e43b692908ec34990ef22ac')

pkgver() {
  cd Claude-Cage
  git describe --long --tags --match 'v[0-9]*' --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/; s/-/./g'
}

prepare() {
  cd Claude-Cage
  patch -Np1 -i "$srcdir/arch-build.patch"
  sed -i '/"Linux 版本使用系统安装包更新。请保存工作、停止环境并退出 Cage，再安装新版 /s/\.deb/claude-cage-git/g' \
    ui/src/backend-message.mjs ui/src/backend-message.test.mjs ui/src/locales/*.json
  sed -i 's/\\.deb/claude-cage-git/' ui/src/backend-message.test.mjs

  # Follow the verified source pin from the same Cage revision as the build.
  local core_source archive source_url checksum
  core_source=$(node scripts/proxy-core.mjs get source)
  IFS=$'\t' read -r archive source_url checksum <<< "$core_source"
  node scripts/fetch-build-artifact.mjs "$source_url" "$checksum" "$SRCDEST/$archive"
  mkdir -p "$srcdir/mihomo"
  bsdtar -xf "$SRCDEST/$archive" -C "$srcdir/mihomo" --strip-components 1
}

build() {
  export GOTOOLCHAIN=local
  export GOFLAGS='-mod=readonly -buildvcs=false'

  cd "$srcdir/Claude-Cage"
  local core_version
  core_version=$(node scripts/proxy-core.mjs get version)
  make -C "$srcdir/mihomo" linux-amd64-compatible BRANCH=aur VERSION="$core_version" \
    BUILDTIME="$(date -u -d "@$SOURCE_DATE_EPOCH")"

  mkdir -p _output/linux-deps
  install -m755 "$srcdir/mihomo/bin/mihomo-linux-amd64-compatible" _output/linux-deps/mihomo
  install -m644 "$srcdir/mihomo/LICENSE" _output/linux-deps/LICENSE
  local core_source archive source_url checksum
  core_source=$(node scripts/proxy-core.mjs get source)
  IFS=$'\t' read -r archive source_url checksum <<< "$core_source"
  printf 'Mihomo %s (GPL-3.0). Built from source.\nSource: %s\nSHA-256: %s\n' \
    "$core_version" "$source_url" "$checksum" > _output/linux-deps/NOTICE

  UV_PYTHON_DOWNLOADS=never bash scripts/build-linux.sh
  magick logo.png -resize 512x512 _output/cage-icon.png
}

package() {
  cd Claude-Cage
  local app=_output/linux-amd64/app
  install -Dm755 "$app/"{cage,cage-desktop,mihomo} -t "$pkgdir/usr/lib/claude-cage"
  install -Dm644 "$app/"{VERSION,cloud-linux-amd64.tar,cloud-linux-amd64.tar.sha256} \
    -t "$pkgdir/usr/lib/claude-cage"
  install -dm755 "$pkgdir/usr/bin"
  ln -s ../lib/claude-cage/cage "$pkgdir/usr/bin/claude-cage"
  ln -s ../lib/claude-cage/cage-desktop "$pkgdir/usr/bin/cage-desktop"

  install -Dm644 packaging/linux/io.github.lee_xeo.Cage.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 _output/cage-icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/io.github.lee_xeo.Cage.png"
  install -Dm644 docs/linux.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  cp -a "$app/licenses/." "$pkgdir/usr/share/licenses/$pkgname/"
}
