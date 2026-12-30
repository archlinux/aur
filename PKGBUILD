# Maintainer: Remco Stoeten <remcostoeten@hotmail.com>

pkgname=kuizer-bin
_pkgname=kuizer
pkgver=0.3.12
pkgrel=1
pkgdesc='Keyboard-driven PC cleaner with deep cleanup of developer files, terminal UI and desktop app (release binaries)'
arch=('x86_64' 'aarch64')
url='https://kuizer.app'
license=('MIT')
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'docker: clean dangling images, stopped containers and build cache'
  'git: pack repositories and delete merged branches'
  'xdg-utils: reveal items in the file manager'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_release="https://github.com/remcostoeten/kuizer/releases/download/v$pkgver"
_raw="https://raw.githubusercontent.com/remcostoeten/kuizer/v$pkgver/packaging"
source=(
  "$_pkgname-gui-32x32-$pkgver.png::$_raw/icons/32x32.png"
  "$_pkgname-gui-128x128-$pkgver.png::$_raw/icons/128x128.png"
  "$_pkgname-gui-256x256-$pkgver.png::$_raw/icons/256x256.png"
  "$_pkgname-gui-512x512-$pkgver.png::$_raw/icons/512x512.png"
)
source_x86_64=(
  "$_pkgname-x86_64-$pkgver.tar.xz::$_release/$_pkgname-x86_64-unknown-linux-gnu.tar.xz"
  "$_pkgname-gui-x86_64-$pkgver.tar.xz::$_release/$_pkgname-gui-x86_64-unknown-linux-gnu.tar.xz"
)
source_aarch64=(
  "$_pkgname-aarch64-$pkgver.tar.xz::$_release/$_pkgname-aarch64-unknown-linux-gnu.tar.xz"
  "$_pkgname-gui-aarch64-$pkgver.tar.xz::$_release/$_pkgname-gui-aarch64-unknown-linux-gnu.tar.xz"
)
sha256sums=('3cfff865046221f50081d58b154cba5de59d9371e3f34a460ccaf917a626f403'
            '08691df3692171bf6aa79a2a49443f771f163cdb352b5da7fbe2b06f5045c44e'
            '92e95c6e09aa08dfffa29892abbf49a21df2e77473d321ac7c170f9e092bd550'
            '90d44cd1c5bc65e6388c8bed753ebac2f72753db5c37c66f648d519a3c72dc66')
sha256sums_x86_64=('3cb4e5e95bd19b9d1e8808363979a02845ed6c94d654aec4b8c1d9e72cb8d747'
                   '3d716459b55f12c3e4c8f17550f903b7c7dba424b5fe3f0d42a3aac56b333a18')
sha256sums_aarch64=('28f62b424ef87f66c1ce3d8529a7a520f7ea3d4169f0bb375f5d2dd6e7e153f6'
                    '22b830e17f7986dda045e76c6936d51b66b284f9fb991d43eb874ff589a047ab')

_generate() {
  local exe=$1
  local out=$2
  mkdir -p "$out/man"
  "$exe" generate completions bash > "$out/kuizer.bash"
  "$exe" generate completions zsh > "$out/_kuizer"
  "$exe" generate completions fish > "$out/kuizer.fish"
  "$exe" generate man --out "$out/man"
}

_install_generated() {
  local dir=$1
  [[ -d $dir ]] || return 0
  install -Dm644 "$dir/kuizer.bash" "$pkgdir/usr/share/bash-completion/completions/kuizer"
  install -Dm644 "$dir/_kuizer" "$pkgdir/usr/share/zsh/site-functions/_kuizer"
  install -Dm644 "$dir/kuizer.fish" "$pkgdir/usr/share/fish/vendor_completions.d/kuizer.fish"
  install -Dm644 -t "$pkgdir/usr/share/man/man1" "$dir"/man/*.1
}

build() {
  # 0.1.3 and older read `kuizer generate` as a folder to scan.
  if (( $(vercmp "$pkgver" 0.1.3) > 0 )); then
    _generate "$_pkgname-$CARCH-unknown-linux-gnu/kuizer" generated
  fi
}

package() {
  local cli="$_pkgname-$CARCH-unknown-linux-gnu"
  local gui="$_pkgname-gui-$CARCH-unknown-linux-gnu"

  install -Dm755 "$cli/kuizer" "$pkgdir/usr/bin/kuizer"
  install -Dm755 "$gui/kuizer-gui" "$pkgdir/usr/bin/kuizer-gui"
  install -Dm644 "$gui/kuizer-gui.desktop" "$pkgdir/usr/share/applications/kuizer-gui.desktop"
  install -Dm644 "$gui/kuizer-gui.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/kuizer-gui.svg"
  if [[ -f $gui/com.remcostoeten.kuizer-symbolic.svg ]]; then
    install -Dm644 "$gui/com.remcostoeten.kuizer-symbolic.svg" \
      "$pkgdir/usr/share/icons/hicolor/symbolic/apps/kuizer-gui-symbolic.svg"
  fi
  for size in 32 128 256 512; do
    install -Dm644 "$_pkgname-gui-${size}x${size}-$pkgver.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/kuizer-gui.png"
  done
  _install_generated generated
  install -Dm644 "$cli/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$cli/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
