# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.

pkgname=mikumikubeam-git
pkgver=r45.ad5d4de
pkgrel=2
pkgdesc="An open-source network stresser tool but it's Hatsune Miku (Git version)"
arch=('x86_64')
url="https://github.com/sammwyy/MikuMikuBeam"
license=('MIT')
depends=('glibc' 'bash')
makedepends=('go' 'git' 'nodejs' 'npm')
provides=('mikumikubeam')
conflicts=('mikumikubeam')
options=('!debug' '!strip')
install=mikumikubeam-git.install

source=("$pkgname::git+https://github.com/sammwyy/MikuMikuBeam.git"
        "mmb-server.service")
sha256sums=('SKIP'
            'SKIP')
validpgpkeys=()

pkgver() {
    cd "$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$pkgname"

    # Build the web client
    cd web-client
    npm install --no-audit --no-fund
    npm run build
    cd ..

    # Build the Go server and CLI; go.sum already has all dependencies
    export CGO_ENABLED=0
    go build -trimpath -ldflags="-s -w" -o bin/mmb-server ./cmd/mmb-server
    go build -trimpath -ldflags="-s -w" -o bin/mmb-cli ./cmd/mmb-cli
}

package() {
    cd "$pkgname"
    install -Dm755 bin/mmb-server "$pkgdir/usr/bin/mmb-server"
    install -Dm755 bin/mmb-cli "$pkgdir/usr/bin/mmb-cli"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # The server looks for web-client/dist and data/ relative to its working
    # directory (WorkingDirectory=/usr/share/mikumikubeam in the unit).
    install -dm755 "$pkgdir/usr/share/mikumikubeam/web-client"
    cp -r web-client/dist/public "$pkgdir/usr/share/mikumikubeam/web-client/dist"
    # data/ (the server resolves data/proxies.txt relative to its cwd) is a
    # symlink into the state directory; ship the directory too so the link
    # is valid right after install (post_install fills it with the default files).
    install -dm755 "$pkgdir/var/lib/mikumikubeam"
    ln -s /var/lib/mikumikubeam "$pkgdir/usr/share/mikumikubeam/data"

    install -Dm644 "$srcdir/mmb-server.service" "$pkgdir/usr/lib/systemd/system/mmb-server.service"
}
