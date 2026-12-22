# Maintainer: Lucas Schwiderski <lucas@lschwiderski.de>
_pkgname=sesh
pkgname=${_pkgname}-bin
pkgver=2.39.0
pkgrel=1
pkgdesc="Smart multiplexer session manager"
arch=("x86_64" "aarch64" "i686")
url="https://github.com/joshmedeski/sesh"
license=("MIT")
depends=('sh')
optdepends=(
    'defuddle: richer page rendering for sesh url --preview'
    'git: clone repos and manage git worktrees'
    'github-cli: GitHub issue and PR titles, worktree checkout'
    'glab: GitLab issue and MR titles, worktree checkout'
    'herdr-app-bin: Herdr desktop app as the multiplexer backend'
    'herdr-bin: herdr as the multiplexer backend'
    'jujutsu: clone with jj and manage jj workspaces'
    'rex-bin: Rex as the multiplexer backend'
    'tmux: default multiplexer backend'
    'tmuxinator: list tmuxinator projects as sessions'
    'wl-clipboard: read issue and PR URLs from the Wayland clipboard'
    'xclip: read issue and PR URLs from the X11 clipboard'
    'xdg-utils: open links from sesh url'
    'xsel: read issue and PR URLs from the X11 clipboard, alternative to xclip'
)
provides=('sesh')
conflicts=('sesh')
source_x86_64=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_x86_64.tar.gz")
source_i686=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_i386.tar.gz")
source_aarch64=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}_Linux_arm64.tar.gz")
source=("${_pkgname}.sh")
sha256sums_x86_64=('c51a043c4ab7dd06ec842e10fdd86933aecfc77231772e50b4a5a7705b65bae0')
sha256sums_aarch64=('dc039ea71eadc1e971139a626813670ef12555c5995e45f70277635c283a485d')
sha256sums_i686=('31232c4660bdd6344edc710289d3905b4628c0955b76cf7c33a0f85c39bba88d')
sha256sums=('a489db7885d8d21cbe9940e8e3ee4a54176f508bd83a0a75eaa10a494a09695a')

package() {
    install -Dm755 $_pkgname "$pkgdir/usr/lib/$_pkgname/$_pkgname"
    install -Dm644 share/man/man1/sesh.1 "$pkgdir/usr/share/man/man1/${_pkgname}.1"
    install -Dm755 "$srcdir/${_pkgname}.sh" "$pkgdir/usr/bin/$_pkgname"
}
