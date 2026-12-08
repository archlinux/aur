# Builds the newest tagged release straight from upstream git: pkgver is
# resolved from the latest v* tag, so no manual version/checksum bump is
# needed when upstream pushes a new tag.
pkgname=ccp_tree
pkgver=1.3.0
pkgrel=1
pkgdesc="ccp: 📄 Snapshot, 📋 blueprint, 🏗️ scaffold. Instantly capture project structure & files to Markdown/.tree, then regenerate anywhere."
arch=('x86_64' 'aarch64')
url="https://github.com/AradPilevarJavid/ccp_tree"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo' 'git')
# ring's prebuilt assembly objects do not survive makepkg's global -flto.
options=('!lto')

source=("$pkgname::git+https://github.com/AradPilevarJavid/ccp_tree.git")
sha256sums=('SKIP')

# Newest upstream tag (vX.Y.Z), resolved from the remote so it stays correct
# even when the working copy sits on a detached tag checkout.
_latest_tag() {
    git -C "$srcdir/$pkgname" ls-remote --tags --refs origin 'refs/tags/v*' \
        | sed 's#.*refs/tags/##' \
        | grep -E '^v[0-9]+(\.[0-9]+)+$' \
        | sort -V | tail -n1
}

pkgver() {
    local tag
    tag=$(_latest_tag)
    if [[ -z $tag ]]; then
        echo "error: no vX.Y.Z tags found upstream" >&2
        return 1
    fi
    printf '%s' "${tag#v}"
}

prepare() {
    cd "$srcdir/$pkgname"

    local tag
    tag=$(_latest_tag)
    if [[ -z $tag ]]; then
        echo "error: no vX.Y.Z tags found upstream" >&2
        return 1
    fi
    git checkout --quiet --force "$tag"
}

build() {
    cd "$srcdir/$pkgname"

    cargo build --release --locked --bins
}

package() {
    cd "$srcdir/$pkgname"

    install -Dm755 target/release/ccp "$pkgdir/usr/bin/ccp"
    target/release/ccp-mangen --output-dir "$srcdir/man"
    install -d "$pkgdir/usr/share/man/man1"
    install -m644 "$srcdir"/man/*.1 "$pkgdir/usr/share/man/man1/"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
