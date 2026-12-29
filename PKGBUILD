pkgname=nexus-player-git
pkgver=1.0.0.r0.g
pkgrel=1
pkgdesc='Native Emby and Jellyfin desktop player with libmpv (development branch)'
arch=('x86_64')
url='https://github.com/MareDevi/nexus'
license=('MIT')
depends=('gtk4>=4.16' 'mpv')
makedepends=('git' 'cargo' 'clang' 'wayland-protocols')
optdepends=('libsecret: system credential storage')
provides=('nexus-player')
conflicts=('nexus-player' 'nexus-bin')
# GCC LTO objects cannot be linked into the Rust QuickJS proc macro by lld.
options=('!strip' '!lto' '!debug')
_nshver=0.11.1
source=("git+$url.git#branch=main"
        "nsh-${_nshver}-linux-x86_64.tar.gz::https://github.com/longbridge/nsh/releases/download/v${_nshver}/nsh-linux-x86_64.tar.gz")
sha256sums=('SKIP'
            '2458511b198e31e2c561a5ca4ac34bc84d0f4bcf3359eff6980d3c23385087b5')

pkgver() {
    cd "$srcdir/nexus"
    local tag
    tag=$(git tag --merged HEAD --list 'v*' | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -1)
    if [[ -n $tag ]]; then
        printf '%s.r%s.g%s' "${tag#v}" "$(git rev-list --count "$tag"..HEAD)" "$(git rev-parse --short HEAD)"
    else
        printf '0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    fi
}

build() {
    cd "$srcdir/nexus"
    export PATH="$srcdir/nsh/bin:/usr/bin:$PATH"
    nsh package --target linux --out "$srcdir/build"
    tar -xf "$srcdir"/build/*.tar.gz -C "$srcdir"
    cp LICENSE assets/shaders/THIRD_PARTY_LICENSES.md "$srcdir/Nexus/"
}

package() {
    cd "$srcdir/Nexus"
    install -dm755 "$pkgdir/opt/nexus" "$pkgdir/usr/bin"
    cp -a Nexus nsh "$pkgdir/opt/nexus/"
    chmod 755 "$pkgdir/opt/nexus/Nexus"
    ln -s /opt/nexus/Nexus "$pkgdir/usr/bin/nexus"
    ln -s /opt/nexus/Nexus "$pkgdir/usr/bin/Nexus"
    local id=moe.maredevi.nexus
    install -Dm644 "$id.desktop" -t "$pkgdir/usr/share/applications"
    install -Dm644 "$id.metainfo.xml" -t "$pkgdir/usr/share/metainfo"
    install -Dm644 "$id.png" -t "$pkgdir/usr/share/icons/hicolor/512x512/apps"
    install -Dm644 "$id.png" -t "$pkgdir/usr/share/pixmaps"
    install -Dm644 LICENSE THIRD_PARTY_LICENSES.md -t "$pkgdir/usr/share/licenses/$pkgname"
}
