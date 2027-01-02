pkgname=waveloggate-git
pkgdesc="CAT and WSJT-X Bridge for WaveLog"
pkgver=2.2.5
pkgrel=1
arch=('x86_64')
makedepends=(
    'git'
    'go'
    'bun'
)
depends=(
    'webkit2gtk-4.1'
    'hamlib'
)
provides=('waveloggate')
conflicts=('waveloggate' 'waveloggate-bin')
url="https://github.com/wavelog/WaveLogGate"
license=('MIT')
# graphic license: MIT
# source graphic: https://www.wavelog.org/wp-content/uploads/2024/04/wavelog_icon_only.png
source=(
    "WaveLogGate::git+https://github.com/wavelog/WaveLogGate#tag=v$pkgver"
    "WaveLogGate.sh"
    "WaveLogGate.desktop"
    "wavelog_icon_only.png"
)
sha256sums=('8cee52dd216805b266766879db444e2198e4b227be1db8b477eb3bda38e19621'
            '1f42c3eedc034ef363388224d05284b686ba94769650e1a2359f304c849197cb'
            '593e1c6e902130d0c911e34f5d26f1e4d2703327b814c94ae82be04e1c2d80bb'
            'aa5da810c4c84cbde4b79445e2fb1195c61d4f9b5c85eafa4bc2867b3d16a39d')


options=(!lto !debug)
# not needed - javascript

build () {
    cd WaveLogGate

    local go_version
    local wails_version
    go_version="$(awk '$1 == "go" { print $2; exit }' go.mod)"
    wails_version="$(awk '$1 == "github.com/wailsapp/wails/v2" { print $2; exit }' go.mod)"

    if [[ -z "${go_version}" || -z "${wails_version}" ]]; then
        error "Unable to determine the Go or Wails version from go.mod"
        return 1
    fi

    GOTOOLCHAIN="go${go_version}" \
        go run "github.com/wailsapp/wails/v2/cmd/wails@${wails_version}" \
        build -clean -tags webkit2_41
}

package() {
    mkdir -p "${pkgdir}/opt/WaveLogGate"
    mkdir -p "${pkgdir}/usr/share/pixmaps"
    mkdir -p "${pkgdir}/usr/share/applications/"
    cp -r WaveLogGate "${pkgdir}/opt"
    rm -rf "${pkgdir}/opt/WaveLogGate/.git" "${pkgdir}/opt/WaveLogGate/.github" 
    mkdir -p "${pkgdir}/usr/bin/"
    install -m755 -Dt "${pkgdir}/usr/bin" "${srcdir}/WaveLogGate.sh"
    install -m644 -Dt "${pkgdir}/usr/share/applications" "${srcdir}/WaveLogGate.desktop"
    install -m644 -Dt "${pkgdir}/usr/share/pixmaps" "${srcdir}/wavelog_icon_only.png"
}
