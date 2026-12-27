# Maintainer: alcxyz <alcxyz@users.noreply.github.com>
# Source: https://github.com/alcxyz/DankAIUsage/tree/main/aur
# scripts/aur-package.sh fills in pkgver and _commit.
pkgname=dux-shell-plugin-dankaiusage
pkgver=3.0.1
_commit=7facbebde3518674b3557323de43175785d4d5c2
pkgrel=1
pkgdesc='Codex and Claude usage plugin for Dux Shell (DMS)'
arch=(x86_64 aarch64)
url=https://github.com/alcxyz/DankAIUsage
license=(MIT)
depends=('dux-shell>=2.0.0' glibc libnotify)
optdepends=('openai-codex: Codex quotas and resets'
            'claude-code: Claude quotas')
makedepends=(git go python)
install=$pkgname.install
source=("DankAIUsage::git+$url.git#commit=$_commit")
# The commit ID already identifies the source.
sha256sums=(SKIP)

build() {
  cd DankAIUsage
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  rm -rf "$srcdir/stage"
  # Stops unless this commit carries the release tag of its plugin.json version.
  python scripts/package.py --release --output "$srcdir/stage"
}

# No check(): some tests depend on timing and can fail on a busy machine
# (https://github.com/alcxyz/DankAIUsage/issues/16). CI runs them before a release.

package() {
  install -Dm755 stage/bin/dankaiusage "$pkgdir/usr/bin/dankaiusage"
  # Dux Shell loads system plugins from here.
  install -d "$pkgdir/etc/xdg/quickshell/dms-plugins"
  cp -r --no-preserve=ownership stage/share/dms-plugins/DankAIUsage "$pkgdir/etc/xdg/quickshell/dms-plugins/"
  install -Dm644 DankAIUsage/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
