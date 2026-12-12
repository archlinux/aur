# Maintainer: broisnees <https://github.com/panelab>
# The AUR's a1edit-bin. The release job (.github/workflows/build.yml) updates
# pkgver and the checksums here and pushes it to the AUR.

pkgname=a1edit-bin
pkgver=0.0.1beta
pkgrel=1
_tag=${pkgver/beta/-beta}
pkgdesc='GPU-rendered non-linear video editor with a multitrack timeline, color grading and an audio mixer'
arch=('x86_64' 'aarch64')
url='https://github.com/panelab/a1edit'
license=('MIT')
depends=('glibc' 'libglvnd' 'fontconfig' 'freetype2' 'libxkbcommon' 'libx11' 'glib2'
         'dbus' 'libva' 'libdrm' 'vulkan-icd-loader' 'libxcb' 'hicolor-icon-theme'
         'shared-mime-info' 'desktop-file-utils')
optdepends=('pipewire: audio playback and recording through PipeWire'
            'noto-fonts: the interface font')
provides=('a1edit')
conflicts=('a1edit')
# The bundled Qt and FFmpeg libraries are used as shipped.
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$_tag/a1edit_${_tag}_amd64.deb")
source_aarch64=("$url/releases/download/v$_tag/a1edit_${_tag}_arm64.deb")
sha256sums_x86_64=('aee4c57f47a27b6dbee7ef714d6b86eb10dd1f172a1b47107e033afba75e3d1d')
sha256sums_aarch64=('b1356b584f609aa55b59d87ee36532235f91a9379203a3888fcc54b30a0f1bf9')
noextract=("a1edit_${_tag}_amd64.deb" "a1edit_${_tag}_arm64.deb")

package() {
    bsdtar -xOf "$srcdir"/a1edit_${_tag}_*.deb 'data.tar.*' | bsdtar -xf - -C "$pkgdir"
    chmod 755 "$pkgdir" "$pkgdir"/opt "$pkgdir"/usr
    # pacman updates A1Edit, so it never offers its own updates.
    touch "$pkgdir"/opt/a1edit/bin/no-update-check
    install -Dm644 "$pkgdir"/usr/share/doc/a1edit/copyright "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
