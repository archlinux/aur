# Maintainer: Ismet Togay <ismet.togay at gmail dot com>

pkgname=auggie
pkgver=1.3.1
pkgrel=2
pkgdesc="Agentic AI coding CLI from Augment Code with codebase-aware context"
arch=('any')
url="https://github.com/augmentcode/auggie"
license=('LicenseRef-auggie')
# Without fd and ripgrep, prebuilt copies are downloaded from GitHub at runtime
depends=(
  'bash'
  'fd'
  'nodejs>=22.19.0'
  'ripgrep'
)
optdepends=(
  'git: repository detection, worktrees and git-hosted extensions'
  'github-cli: pull request status'
  'libnotify: desktop notifications'
  'npm: install extensions from the npm registry (needs a user-writable npm prefix)'
  'which: needed with wl-clipboard to copy text on Wayland'
  'wl-clipboard: clipboard support on Wayland'
  'xclip: clipboard support on X11'
  'xdg-utils: open the sign-in page in a browser'
)
# Former name of this package
conflicts=('auggie-bin')
replaces=('auggie-bin')
source=("https://registry.npmjs.org/@augmentcode/$pkgname/-/$pkgname-$pkgver.tgz"
        "$pkgname.sh")
# The tarball's sum is the registry's dist.integrity value, hex-encoded
sha512sums=('da18e6e3fd36da658950f10212dc58ae3ee7b687218fc697a5fcdd1c1c5eb08240d00813b9c4f7707bcaca574a8e0116a9864d0902541d21ed52d44dd27fe2a8'
            '7b799a260418d78d2de3559a746d938214994d7079e35e13b26c1c8641d494be3af5f39b05e887e950fdf61bef607e3c828dc795fb452173a0f79ffce0a5121f')

check() {
  cd package

  # Ignore the builder's home and settings such as PI_OFFLINE or NODE_OPTIONS
  local _out _auggie=(env -i PATH="$PATH" HOME="$srcdir/home" node auggie-v2.mjs)
  mkdir -p "$srcdir/home"

  _out="$("${_auggie[@]}" --version)"
  [[ "${_out%%$'\n'*}" == "$pkgver" ]]
  "${_auggie[@]}" --check-indexing-worker

  # Outside node_modules, upstream refuses to self-upgrade over pacman's files
  if _out="$("${_auggie[@]}" upgrade --skip-confirmation 2>&1)"; then
    echo "self-upgrade was not refused: $_out" >&2
    return 1
  fi
  [[ "$_out" == *"Couldn't safely update this installation"* ]]
}

package() {
  install -Dm755 "$pkgname.sh" "$pkgdir/usr/bin/$pkgname"

  # Copy the whole tree so that files added by new releases are not missed.
  # The optional native modules are left out: koffi is only used on Windows, and
  # node-pty only for remote terminals in 'auggie daemon'
  install -d "$pkgdir/usr/lib"
  cp -R package "$pkgdir/usr/lib/$pkgname"

  install -Dm644 package/LICENSE.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
