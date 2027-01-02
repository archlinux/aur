# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
_pkgname=mi-agent-desktop
pkgname=mi-agent-desktop-bin
pkgver=0.0.1
pkgrel=1
pkgdesc='mi agent: native desktop app for mi, an AI agent. Opens instantly, light and fast'
arch=('x86_64')
url='https://github.com/miyu-agent/mi-agent-desktop'
license=('AGPL-3.0-or-later')
depends=('glibc' 'libgcc' 'wayland' 'fontconfig' 'freetype2' 'harfbuzz' 'libxkbcommon' 'hicolor-icon-theme')
optdepends=('mi-agent: required to talk to models, unless mi is in ~/.local/bin'
            'git: show what each turn changed, and the Git page'
            'vulkan-driver: draw with the GPU'
            'google-chrome: web pages beside the conversation'
            'chromium: the same'
            'libjpeg-turbo: show those pages'
            'xdg-desktop-portal: choose files and folders'
            'xdg-utils: open links and folders'
            'librsvg: show SVG pictures, formulas and diagrams'
            'gdk-pixbuf2: show other pictures'
            'curl: titles and icons of links, and pictures on the web'
            'imagemagick: attach pictures that are too large, or of a kind models cannot read'
            'ttf-nerd-fonts-symbols: the same icons for steps as in the terminal')
# It was called litemiyu-desktop before. mi-agent-desktop 0.0.1-1 had the files itself; since 0.0.1-2 it only depends on this package.
provides=("$_pkgname=$pkgver" "litemiyu-desktop=$pkgver")
conflicts=('litemiyu-desktop' 'mi-agent-desktop<0.0.1-2')
replaces=('litemiyu-desktop')
# The package from the release page, unpacked as it is. Nothing is compiled here.
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64.pkg.tar.zst")
sha256sums=('78b7157659f738f4cd64c25419b7ecf0767f0dc1fb6109d0ae1c375e41b2194f')
options=('!strip' '!debug')

package() {
  cp -a usr "$pkgdir/"
}
