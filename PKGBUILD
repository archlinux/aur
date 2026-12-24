# Maintainer: AntiApple4life <antiapple@antiapple.net>
pkgname=emerald-legacy-launcher-git
pkgver=2.0.0.r0.gdb7b111
pkgrel=1
pkgdesc="FOSS, cross-platform launcher for Minecraft Legacy Console Edition"
arch=('x86_64')
url="https://github.com/LCE-Hub/LCE-Emerald-Launcher"
license=('GPL-3.0')
depends=('sdl3' 'libcurl.so' 'libarchive' 'libwebp' 'sqlite3')
makedepends=('cmake' 'make')
provides=('emerald-legacy-launcher')
provides=('emerald-legacy-launcher')
#source=("${pkgname}-${pkgver}.tar.gz::https://github.com/LCE-Hub/LCE-Emerald-Launcher/archive/refs/tags/v${pkgver}.tar.gz")
#sha256sums=('3d28aa73e6ff142bed58404a1b94b7490caf1d5d53be2ea5a345e673fabee404')
_reponame="LCE-Emerald-Launcher"
source=(
  "git+https://github.com/LCE-Hub/LCE-Emerald-Launcher.git#tag=v${pkgver}"
  "shared-modules::git+https://github.com/flathub/shared-modules.git"
  "benchmark::git+https://github.com/google/benchmark"
  "googletest::git+https://github.com/google/googletest.git"
  "leveldb::git+https://github.com/google/leveldb.git"
  "DiamondRuntime::git+https://github.com/LCE-Hub/DiamondRuntime.git"
  "discordipc::git+https://github.com/LCE-Hub/discordipc"
  "GoldMapper::git+https://github.com/LCE-Hub/GoldMapper"
  "je2be-emerald::git+https://github.com/LCE-Hub/je2be-emerald.git"
  "Lazuli::git+https://github.com/LCE-Hub/Lazuli"
  "libemeraldformats::git+https://github.com/LCE-Hub/libemeraldformats"
  "minhook::git+https://github.com/TsudaKageyu/minhook.git"
)

sha256sums=(
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
  "SKIP"
)

pkgver() {
  cd "$srcdir/${_reponame}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {

  repo="$srcdir/${_reponame}"
  git -C $repo submodule init
  git -C $repo config submodule.DiamondRuntime.url "file://$srcdir/DiamondRuntime"
  git -C $repo config submodule.GoldMapper.url "file://$srcdir/GoldMapper"
  git -C $repo config submodule.Lazuli.url "file://$srcdir/Lazuli"
  git -C $repo config submodule.flatpak/shared-modules.url "file://$srcdir/shared-modules"
  git -C $repo config submodule.src/Formats.url "file://$srcdir/libemeraldformats"
  git -C $repo config submodule.src/discord_ipc_cpp.url "file://$srcdir/discordipc"
  git -C $repo config submodule.third_party/je2be-emerald.url "file://$srcdir/je2be-emerald"
  git -C $repo config submodule.third_party/leveldb.url "file://$srcdir/leveldb"
  git -C $repo -c protocol.file.allow=always submodule update

  repo="$srcdir/${_reponame}/GoldMapper"
  git -C $repo submodule init
  git -C $repo config submodule.third_party/minhook.url "file://$srcdir/minhook"
  git -C $repo -c protocol.file.allow=always submodule update

  repo="$srcdir/${_reponame}/third_party/leveldb"
  git -C $repo submodule init
  git -C $repo config submodule.third_party/benchmark.url "file://$srcdir/benchmark"
  git -C $repo config submodule.third_party/googletest.url "file://$srcdir/googletest"
  git -C $repo -c protocol.file.allow=always submodule update

}

build() {
  cd "$srcdir/${_reponame}"
  cmake -S . -B build
  cmake --build build
}

package() {
  cd "$srcdir/${_reponame}"
  mkdir dist
  cp build/src/emerald-legacy-launcher README.md LICENSE dist/
  sh pkg/linux/deb.sh --version ${pkgver} --dist dist --out aurstaging
  cd "aurstaging"
  bsdtar xf "LCE Emerald Launcher_${pkgver}_amd64.deb"
  tar -xvf data.tar.gz -C ${pkgdir}
}
