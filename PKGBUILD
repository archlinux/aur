# Maintainer: goatty-dev <https://github.com/goatty-dev/goatty>
#
# The AUR packages goatty-bin (stable releases) and goatty-prerelease-bin
# (every release, pre-releases included), built from the release archive.
# release.yml fills in pkgname, _ver, pkgver and sha256sums
# (scripts/aur-pkgbuild.sh), tests them, and pushes them to
# ssh://aur@aur.archlinux.org/<pkgname>.git. Don't edit the copies on the AUR;
# change this file.
pkgname=goatty-prerelease-bin
_pkgname=goatty
# The release version. pkgver is the same, except that pacman doesn't allow
# '-' in it, so a pre-release (0.4.4-rc.1) becomes 0.4.4rc.1, which pacman
# sorts before 0.4.4.
_ver=0.4.5-rc.4
pkgver=0.4.5rc.4
pkgrel=1
pkgdesc='GPU-rendered terminal with persistent sessions (pre-releases included)'
arch=('x86_64')
url='https://github.com/goatty-dev/goatty'
license=('MIT OR Apache-2.0')
depends=(
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libstdc++'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
optdepends=('zsh: the managed shell (without it goatty starts your login shell)')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Already stripped (the dist profile); the remote goattyds (static Linux, signed macOS) must stay as built.
options=('!strip' '!debug')
source=("https://github.com/goatty-dev/goatty/releases/download/v$_ver/$_pkgname-$_ver-x86_64-linux.tar.gz")
sha256sums=('fe6d9415b1b42b55d138696c95deb853ec020d5c9cc066dcff6a963e9e390248')

package() {
    cd "$_pkgname-$_ver-x86_64-linux"
    install -Dm755 -t "$pkgdir/usr/bin" goatty goattyd
    # goatty looks for these in ../lib/goatty/remote next to its binary.
    install -Dm755 -t "$pkgdir/usr/lib/goatty/remote" remote/goattyd-*
    install -Dm644 -t "$pkgdir/usr/share/applications" dev.goatty.goatty.desktop
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" goatty.svg
    local b
    for b in goatty goattyd; do
        install -Dm644 "completions/$b.bash" "$pkgdir/usr/share/bash-completion/completions/$b"
        install -Dm644 "completions/_$b" "$pkgdir/usr/share/zsh/site-functions/_$b"
        install -Dm644 "completions/$b.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$b.fish"
    done
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
}
