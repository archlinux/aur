# Maintainer: Remco Stoeten <remcostoeten@hotmail.com>

pkgname=kuizer-bin
_pkgname=kuizer
pkgver=0.3.3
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
sha256sums=('3aad078d1410bb022af434e89ec635561e858fc4a534dcd6efc502f40f987652'
            '201c3c26500ff9973bb1e2ea59b4746b1794249dd4142e9ed8c334d1d3a5c715'
            '66a7473a18ef95497c01907615eac1004b6114ee1d7e8fb49e9a899d4df94998'
            '7224e267d37d831ad4a4431b2ef5f1fa0364f6237b07024767ff8f1125094dee')
sha256sums_x86_64=('529cbc1c37911732bae1fd553890b1f62aabe3c9607fdc8afc3b96ed2c0e03d6'
                   '6c5bb89a792268340f13ca5d536ae7ba224ed778593dd1e942e4eed1d03b29de')
sha256sums_aarch64=('a454295010a1133dec658e32cfea5bd98a95ba29407d880f3fb5c6023b6baf48'
                    '3eb2970882943ad1fab4927374e10b5f02be160df29cf03fa9cb488efd597e4f')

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
