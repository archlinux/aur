# Maintainer: erenkaplan <erenkaplansec@gmail.com>
pkgname=redtty
pkgver=0.2.0
pkgrel=1
# The compiler version this release is made with; see BLOOD_VERSION in .github/workflows/build.yml.
_bloodver=0.0.30
pkgdesc='Browse and watch YouTube from the terminal'
arch=('x86_64' 'aarch64')
url='https://github.com/nulldistrict/redtty'
license=('GPL-3.0-or-later' 'MIT')
depends=('curl' 'glibc' 'yt-dlp')
makedepends=('clang' 'git' 'lld')
optdepends=('mpv: play videos (default player)'
            'vlc: play videos'
            'fzf: fzf interface'
            'rofi: rofi interface'
            'gum: gum interface'
            'wl-clipboard: copy addresses on Wayland'
            'xclip: copy addresses on X11'
            'ffmpeg: convert downloads to audio')
options=('!debug')
_blood=https://github.com/anomalyco/blood/releases/download/v$_bloodver
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("$_blood/blood-$_bloodver-linux-x86_64.tar.gz")
source_aarch64=("$_blood/blood-$_bloodver-linux-arm64.tar.gz")
noextract=("blood-$_bloodver-linux-x86_64.tar.gz" "blood-$_bloodver-linux-arm64.tar.gz")
sha256sums=('19a9e01df6412166f4338c4957fa274b1db392238ce948c5b80adf990d8fdcf1')
sha256sums_x86_64=('634709a5df3dcea0b6922ad6d48c426cfe92987f1457c4a13e678ab4915cf1ab')
sha256sums_aarch64=('db755c912a1de54152ba1cb7bebcc0cf7266356416df4f29e650df3bae96a387')

# Runs the downloaded compiler, with its caches in the build folder.
_run_blood() {
  env -u BLOOD_STD_STORE XDG_CACHE_HOME="$srcdir/cache" BLOOD_PKG_CACHE="$srcdir/cache/pkgs" \
    BLOOD_PKG_OFFICIAL_REPO="$srcdir/blood-libs" BLOOD_TOOLCHAIN=local BLOOD_CPU=generic "$srcdir/blood/blood" "$@"
}

prepare() {
  mkdir -p blood
  bsdtar -xf blood-$_bloodver-linux-*.tar.gz -C blood
  # Fetches the libraries package.lock names; blood then checks them against its hashes. Only
  # their folders are cloned, because blood's own clone of everything gives up after two minutes.
  local libs
  mapfile -t libs < <(sed -n 's|^ *path: "\(.*\)"|/\1/|p' "$pkgname-$pkgver/package.lock")
  rm -rf blood-libs
  git clone --no-checkout --depth 1 --filter=blob:none --branch "v$_bloodver" \
    https://github.com/anomalyco/blood.git blood-libs
  git -C blood-libs sparse-checkout set --no-cone "${libs[@]}" '**/package.blood' '**/workspace.blood'
  git -C blood-libs checkout
  git -C blood-libs config uploadpack.allowFilter true
  git -C blood-libs config uploadpack.allowAnySHA1InWant true
  cd "$pkgname-$pkgver"
  _run_blood pkg fetch
}

build() {
  cd "$pkgname-$pkgver"
  _run_blood build --release --offline --frozen -o redtty
  local shell
  for shell in bash zsh fish; do
    ./redtty completions --$shell > "redtty.$shell"
  done
}

check() {
  cd "$pkgname-$pkgver"
  BLOOD_OFFLINE=1 _run_blood test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 redtty "$pkgdir/usr/bin/redtty"
  install -Dm644 packaging/redtty.desktop "$pkgdir/usr/share/applications/redtty.desktop"
  install -Dm644 redtty.bash "$pkgdir/usr/share/bash-completion/completions/redtty"
  install -Dm644 redtty.zsh "$pkgdir/usr/share/zsh/site-functions/_redtty"
  install -Dm644 redtty.fish "$pkgdir/usr/share/fish/vendor_completions.d/redtty.fish"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" licenses/blood.txt licenses/yt-x.txt
}
