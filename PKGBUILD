# Maintainer: Sosukeaizen <age3dude@gmail.com>
pkgname=front-porch-ai-beta-bin
pkgver=rawhide.20261231.7df01148b
pkgrel=2
pkgdesc="Front Porch AI (Rawhide nightlies)"
arch=('x86_64')
url="https://github.com/linux4life1/front-porch-AI"
license=('AGPL-3.0-or-later')
depends=('gtk3' 'glib2' 'libsecret' 'fuse2' 'gst-plugins-base' 'gst-plugins-good' 'xdg-user-dirs' 'libgomp')
provides=('front-porch-ai-rawhide')
conflicts=('front-porch-ai-rawhide')
options=('!strip' '!debug')
_tag="nightly-rawhide.20261231.7df01148b"
source=("Front_Porch_AI_Nightly-Linux.AppImage::https://github.com/linux4life1/front-porch-AI/releases/download/${_tag}/Front_Porch_AI_Nightly-Linux.AppImage"
        "front-porch-ai.desktop"
        "front-porch-ai.png")
sha256sums=('SKIP'
            'SKIP'
            'SKIP')
noextract=('Front_Porch_AI_Nightly-Linux.AppImage')

package() {
    # Install AppImage
    install -Dm755 "${srcdir}/Front_Porch_AI_Nightly-Linux.AppImage" "${pkgdir}/opt/front-porch-ai-rawhide/front-porch-ai-rawhide.AppImage"

    # Create launcher script
    install -d "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/front-porch-ai-rawhide" <<'EOF'
#!/bin/sh
exec /opt/front-porch-ai-rawhide/front-porch-ai-rawhide.AppImage "$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/front-porch-ai-rawhide"

    # Desktop entry
    install -Dm644 "${srcdir}/front-porch-ai.desktop" "${pkgdir}/usr/share/applications/front-porch-ai-rawhide.desktop"

    # Icon
    install -Dm644 "${srcdir}/front-porch-ai.png" "${pkgdir}/usr/share/pixmaps/front-porch-ai-rawhide.png"
}
