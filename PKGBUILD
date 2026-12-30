# Maintainer: openxlings <https://github.com/openxlings/xlings>
#
# xlings built from the source archive of a release, by the release's steps: the
# mcpp the release pins builds the ok image and the host door of this machine's
# architecture. The two files are those of the release, byte for byte, and are
# installed as xlings-bin installs them.
#
# The build needs the network: mcpp downloads its toolchains into the build
# directory and neither reads nor writes ~/.mcpp or a home of xlings.
#
# A template: .github/workflows/aur-publish.yml writes pkgver, _mcppver and the
# checksums when it publishes the package.
pkgname=xlings
pkgver=2026.12.29.2
pkgrel=1
_mcppver=2026.12.26.1
pkgdesc="Universal package infrastructure with OS-like SubOS isolation"
arch=('x86_64' 'aarch64')
url="https://github.com/openxlings/xlings"
license=('Apache-2.0')
depends=()
makedepends=('git' 'python')
optdepends=('bubblewrap: kernel-enforced SubOS sandboxes'
            'passt: private networks (net=nat) for SubOS sandboxes')
conflicts=('xlings-bin')
options=('!strip' '!debug' '!lto')
source=("https://github.com/openxlings/xlings/releases/download/v${pkgver}/xlings-${pkgver}.tar.gz"
        "https://github.com/mcpp-community/mcpp/releases/download/v${_mcppver}/mcpp-${_mcppver}-openkal-bundle.tar.gz")
sha256sums=('59234530e2da7ff130f35f1df57c329132278eada2237dff0ab15cecc203dbb5'
            'cf9021d968dfc663e2c8629e6f493e1a8ab35032a1a65911df4bfc1ed1170523')

build() {
  cd "$srcdir/xlings-${pkgver}"
  export MCPP_HOME="$srcdir/mcpp-home" MCPP_XLINGS_PROVIDER=builtin
  export PATH="$srcdir/mcpp-${_mcppver}-openkal-bundle/bin:$PATH"
  # makepkg's flags are for the system's compiler.
  unset CFLAGS CXXFLAGS CPPFLAGS LDFLAGS LTOFLAGS
  OKB_ARCHS="$CARCH" bash tools/ci/okb_package.sh image "$srcdir/okb"
  bash tools/ci/okb_package.sh door "$srcdir/okb/xlings-okb"
}

package() {
  local okb="$srcdir/okb/xlings-okb"
  install -Dm755 "$okb/libexec/xlings/linux-$CARCH/xlings-door" "$pkgdir/usr/bin/xlings"
  install -Dm644 "$okb/lib/$CARCH/xlings.oke" "$pkgdir/usr/lib/xlings/$CARCH/xlings.oke"
}
