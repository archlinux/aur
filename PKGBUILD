# Maintainer: Jonas Leder
# Builds the app from the latest master. Published to the AUR by CI whenever this file changes;
# the version is computed from git by pkgver(), so there is nothing to bump here.
pkgname=restman-git
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc='Fast, git-friendly API client (built from the latest master)'
arch=('x86_64')
url='https://jonasled.dev/jonasled/restman'
license=('MIT')
# git: the built-in git integration runs the git binary. dbus: linked by the window toolkit.
depends=('webkit2gtk-4.1' 'gtk3' 'dbus' 'git')
optdepends=('org.freedesktop.secrets: keep the vault key in the system keychain')
# cmake: builds aws-lc, the TLS backend
makedepends=('git' 'rust' 'nodejs' 'pnpm' 'pkgconf' 'cmake')
provides=('restman')
conflicts=('restman')
options=('!strip' '!lto')
source=("$pkgname::git+$url.git#branch=master")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  if v=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    printf '%s' "$v" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' src-tauri/Cargo.toml | head -1)" \
      "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$pkgname"
  export CI=true # pnpm: never prompt
  # package.json pins a pnpm version; use the one installed instead of fetching another into $HOME.
  export npm_config_manage_package_manager_versions=false
  # The repository pins a private npm mirror (.npmrc and tarball URLs in pnpm-lock.yaml). Drop the URLs and
  # use the public registry; the integrity hashes stay in the lockfile, so the packages are still verified.
  sed -i 's/, tarball: [^}]*}/}/' pnpm-lock.yaml
  pnpm install --frozen-lockfile --registry=https://registry.npmjs.org/
  pnpm tauri build --no-bundle
}

package() {
  cd "$pkgname"
  # restcore also builds a command line tool called restman; `tauri build` only builds the application.
  install -Dm755 src-tauri/target/release/restman "$pkgdir/usr/bin/restman"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/restman.png"
  install -Dm644 packaging/aur/restman.desktop "$pkgdir/usr/share/applications/restman.desktop"
}
