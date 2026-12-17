# Maintainer: nyrda <nyrda@keymasq.tools>

# The release's prebuilt assets, which the release workflow builds with
# packaging/aur/voxmasq/PKGBUILD in an Arch container: the pure-Python wheel,
# installed for the system's Python when this package is built, and the
# native tarball with /usr/lib/voxmasq, the systemd user unit, and the
# licenses. The release workflow fills in the checksums, see
# packaging/aur/README.md.

pkgname=voxmasq-bin
_pkgname=voxmasq
pkgver=0.2.1
pkgrel=1
pkgdesc='Streaming dictation for Linux with local Qwen3-ASR or hosted backends and an LLM correction pass (prebuilt)'
arch=('x86_64')
url='https://github.com/nyrda/voxmasq'
# Voxmasq, llama.cpp and the code it links, and the overlay's Rust crates.
license=('MIT' 'Apache-2.0' 'BSD-2-Clause' 'BSD-3-Clause' 'ISC' 'Zlib' 'Unicode-3.0' 'Unlicense')
depends=(
  'fontconfig'
  'glib2'
  'glibc'
  'gtk4'
  'hicolor-icon-theme'
  'keymasq>=0.20.0'
  'libadwaita'
  'libgcc'
  'libgomp'
  'libnotify'
  'libstdc++'
  'pipewire'
  'python'
  'python-gobject'
  'python-tomlkit'
  'python-websockets'
  'vulkan-icd-loader'
  'wl-clipboard'
)
makedepends=('python-installer')
optdepends=(
  'vulkan-radeon: qwen-local on AMD GPUs'
  'vulkan-intel: qwen-local on Intel GPUs'
  'nvidia-utils: qwen-local on NVIDIA GPUs'
  "inter-font: the overlay's typeface, instead of fontconfig's default sans-serif font"
  'pi-coding-agent: the correction pass through pi'
  'claude-code: the correction pass through Claude Code'
  'openai-codex: the correction pass through Codex'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The native files are stripped already.
options=('!strip' '!debug')
_release="https://github.com/nyrda/voxmasq/releases/download/v$pkgver"
source=("$_release/$_pkgname-$pkgver-py3-none-any.whl")
source_x86_64=("$_release/$_pkgname-native-$pkgver-x86_64.tar.zst")
noextract=("$_pkgname-$pkgver-py3-none-any.whl")
sha256sums=('609e9cf2b4caec04aa17128932c1ae7faa96c75ea8ef5b3ce9aa47dde7683f3a')
sha256sums_x86_64=('748211e2d6a1578380f7dac0b34154106f46e1961d1656f54dae068d4543fcce')

package() {
  python -m installer --destdir="$pkgdir" "$_pkgname-$pkgver-py3-none-any.whl"
  sed -i 's|^Exec=voxmasq |Exec=/usr/bin/voxmasq |' \
    "$pkgdir/usr/share/applications/tools.keymasq.Voxmasq.desktop"

  local native="$_pkgname-native-$pkgver-$CARCH"
  install -d "$pkgdir/usr/lib" "$pkgdir/usr/share/licenses"
  cp -a --no-preserve=ownership "$native/lib/voxmasq" "$native/lib/systemd" "$pkgdir/usr/lib/"
  cp -a --no-preserve=ownership "$native/licenses" "$pkgdir/usr/share/licenses/$pkgname"
}
