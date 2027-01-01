# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=jieqiao-bin
pkgver=1.4.0
pkgrel=2
pkgdesc="Simple Proton wrapper for running Windows executables"
arch=('x86_64')
url="https://github.com/Shorin-Linux/jieqiao"
license=('MIT')
depends=('bash' 'python' 'curl' 'gamescope' 'glibc' 'gcc-libs' 'wayland' 'libxkbcommon' 'harfbuzz' 'freetype2' 'fontconfig'
         'hicolor-icon-theme')
optdepends=(
  'steam: Steam runtime support'
  'lutris: Lutris runner support'
  'mangohud: performance overlay for --mangohud'
  'libnotify: desktop notifications during first run'
  'wget: alternative downloader'
  'passt: separate network namespace for game accelerators (--netns)'
  'gcc: Steam overlay for games in the separate network'
  'xdg-desktop-portal: browse for files'
  'python-gobject: type Chinese with fcitx5 in Gamescope'
  'vulkan-driver: draw the windows with the GPU'
  'lib32-cairo: 32-bit programs with PROTON_USE_WOW64=0'
)
options=('!debug' '!strip')
provides=("jieqiao=$pkgver" 'shorin-proton-wrapper')
conflicts=('jieqiao' 'shorin-proton-wrapper')
replaces=('shorin-proton-wrapper' 'shorin-proton-wrapper-git')
source=("$url/releases/download/v$pkgver/jieqiao_${pkgver}_amd64.deb")
noextract=("${source[0]##*/}")
sha256sums=('9abda9160dfef005ab261ae93638da50944dcd29d8c23869fb6b80d275203e23')

package() {
  bsdtar -xOf "${source[0]##*/}" 'data.tar*' | bsdtar -xpf - -C "$pkgdir"
  install -Dm644 "$pkgdir/usr/share/doc/jieqiao/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -r "$pkgdir/usr/share/doc"
  # The links in the deb have no permissions, which pacman -Qkk would complain about.
  find "$pkgdir" -type l -exec sh -c 'ln -sfn "$(readlink "$1")" "$1"' _ {} \;
}
