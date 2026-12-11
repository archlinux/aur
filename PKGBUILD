# Maintainer: Emiliopg91 <ojosdeserbio@gmail.com>
pkgname=rog-perf-tuner-git
pkgver=5.1.0.r5.g63e794e
pkgrel=1
pkgdesc="An utility to manage Asus Rog laptop performance and RGB lighting"
arch=(
  'x86_64'
)
url="https://github.com/Emiliopg91/RogPerfTuner"
packager="Emiliopg91 <ojosdeserbio@gmail.com>"
license=(
  'GPL-3.0-or-later'
  'BSD-3-Clause'
)
source=(
  "git+$url.git#branch=main"
)
sha256sums=(
  'SKIP'
)
options=(
  '!debug'
  '!lto'
)
provides=('rog-perf-tuner')
replaces=('rog-perf-tuner')
conflicts=('rog-perf-tuner')
depends=(
  'asusctl'
  'coreutils'
  'curl'
  'hicolor-icon-theme'
  'konsole'
  'power-profiles-daemon'
  'psmisc'
  'util-linux'
  'webkit2gtk-4.1'
)
makedepends=(
  'base-devel'
  'clang'
  'git'
  'just'
  'npm'
  'pkgconf'
  'pnpm'
  'python'
  'rust'
  'unzip'
  'zip'
)
optdepends=(
  'mangohud-git: Monitoring FPS, temperatures, CPU/GPU load and more'
  'scx-scheds: Use sched-ext schedulers'
  'switcheroo-control: Allow GPU selector for games'
  'steam: Define and apply automatically performance configurations for games'
)

install=rog-perf-tuner-git.install

pkgver() {
    cd "$srcdir/RogPerfTuner"
    git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "$srcdir/RogPerfTuner"

    git submodule init
    git submodule sync
    git submodule update --init --recursive --depth 1
}

build() {
    cd "$srcdir/RogPerfTuner"

    export CARGO_BUILD_JOBS=$(nproc)
    if [ -z "$GITHUB_ACTIONS" ] && [ -z "$CI" ]; then
        export RUSTFLAGS="-C target-cpu=native"
    fi

    GIT_RELEASE=1 just build
}

package() {
    cd "$srcdir/RogPerfTuner"

    install -Dm755 src-tauri/target/release/rog-perf-tuner "$pkgdir/usr/bin/rog-perf-tuner"

    install -d "$pkgdir/usr/share/rog-perf-tuner"
    cp -r build/assets/* "$pkgdir/usr/share/rog-perf-tuner/"
    chmod -R 755 "$pkgdir/usr/share/rog-perf-tuner/"
    install -Dm644 resources/60-rog-perf-tuner.rules "$pkgdir/usr/lib/udev/rules.d/60-rog-perf-tuner.rules"
    rm "$pkgdir/usr/share/rog-perf-tuner/suggestions.yaml"

    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE build/THIRD-PARTY-LICENSES
    install -Dm644 src-tauri/src/lighting/LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.lighting"
    install -Dm644 submodules/RccDeckyCompanion/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.RccDeckyCompanion"

    install -Dm755 resources/RogPerfTuner.desktop "$pkgdir/usr/share/applications/rog-perf-tuner.desktop"

    install -Dm644 resources/completion-bash \
        "$pkgdir/usr/share/bash-completion/completions/rog-perf-tuner"
}
