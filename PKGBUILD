# Maintainer: broisnees <https://github.com/panelab>
# Written by bin/package-manifests in https://github.com/panelab/a1edit; the release job pushes it here.

pkgname=a1edit-bin
pkgver=0.0.2beta
pkgrel=1
_tag=0.0.2-beta
pkgdesc='GPU-rendered non-linear video editor with a multitrack timeline, color grading and an audio mixer'
arch=('x86_64' 'aarch64')
url='https://github.com/panelab/a1edit'
license=('MIT')
depends=('glibc' 'libglvnd' 'fontconfig' 'freetype2' 'libxkbcommon' 'libx11' 'glib2'
         'dbus' 'libva' 'libdrm' 'vulkan-icd-loader' 'libxcb' 'hicolor-icon-theme' 'shared-mime-info'
         'desktop-file-utils')
optdepends=('pipewire: audio playback and recording through PipeWire'
            'noto-fonts: the interface font')
provides=('a1edit')
conflicts=('a1edit')
# The bundled Qt and FFmpeg libraries are used as shipped.
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$_tag/a1edit_${_tag}_amd64.deb")
source_aarch64=("$url/releases/download/v$_tag/a1edit_${_tag}_arm64.deb")
sha256sums_x86_64=('c6557c9261841315724737e5158f330616d27b7d2d19c08eaff1d0ecaa582593')
sha256sums_aarch64=('0da51b93564f18519a7a972ea4e3e8eddb6ba1645ff7f4f25101c65aae2518b3')
noextract=("a1edit_${_tag}_amd64.deb" "a1edit_${_tag}_arm64.deb")

package() {
    bsdtar -xOf "$srcdir"/a1edit_${_tag}_*.deb 'data.tar.*' | bsdtar -xf - -C "$pkgdir"
    chmod 755 "$pkgdir" "$pkgdir"/opt "$pkgdir"/usr
    # pacman updates A1Edit, so it never offers its own updates.
    touch "$pkgdir"/opt/a1edit/bin/no-update-check
    install -Dm644 "$pkgdir"/usr/share/doc/a1edit/copyright "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
