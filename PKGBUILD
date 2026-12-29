# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: amgsk <y.amgsk@gmail.com>

pkgname=meguri
pkgver=0.18.0
pkgrel=1
pkgdesc="Local video and image browser with thumbnails, search, and playback"
arch=(x86_64)
url="https://github.com/zabuton-app/meguri"
license=(MIT)
_electron=electron45
depends=("$_electron" nodejs)
makedepends=(npm asar git)
source=("$pkgname::git+$url#tag=v$pkgver?signed"
        meguri.sh)
sha256sums=('83e0611689e024a24303e94801ae4b0a560e85083ce97ec4fd92090b7ee9c696'
            '0bc5241b88af73eeda275915b7b55aa40b1368b5d45ed857a9b84160b72b171d')
validpgpkeys=(F7BC82CD8E8D72FF345BD098C1C708C07F1A6374)

prepare() {
    cd "$pkgname"
    npm install --cache "$srcdir/npm-cache"
}

build() {
    cd "$pkgname"
    local x86_64=x64
    npx electron-vite build
    npx electron-builder --linux --"${!CARCH}" --dir \
        -c.electronDist="/usr/lib/$_electron" \
        -c.electronVersion="$(</usr/lib/$_electron/version)"
}

package() {
    cd "$pkgname"
    local x86_64=linux-unpacked
    install -Dm755 "$srcdir/$pkgname.sh" "$pkgdir/usr/bin/$pkgname"
    install -d "$pkgdir/usr/lib/$pkgname/"
    asar e "release/${!CARCH}/resources/app.asar" "$pkgdir/usr/lib/$pkgname/"
    rm -rf "$pkgdir/usr/lib/$pkgname/node_modules/ffprobe-static/bin/"{darwin,linux/ia32}
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

