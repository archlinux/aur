# AUR の ame-shell-git(Arch Linux 用)。yay -S ame-shell-git / paru -S ame-shell-git で入る。
# makepkg の決まりで PKGBUILD は bash として読まれるが、関数の中は POSIX sh の書き方だけにしている。
# 依存は scripts/install-arch.sh と同じもの(公式リポジトリだけ)。Zig は Arch のものが新しすぎるので、
# ame-shell が使う 0.13.0 の公式の配布物を取ってきて SHA-256 で確かめる(scripts/pins.sh と同じ値)。
pkgname=ame-shell-git
pkgver=r422.c438d06
pkgrel=1
pkgdesc="SeoritsuOS の Wayland シェル(River 0.5 のウィンドウマネージャを兼ねる。バー・通知・ロック・ランチャー・作戦空間)"
arch=('x86_64')
url="https://github.com/TatsuyaM2667/SeoritsuOS"
license=('GPL-3.0-or-later')
depends=('river' 'xorg-xwayland' 'wayland' 'mesa' 'libglvnd' 'libxkbcommon' 'freetype2' 'harfbuzz' 'fontconfig' 'dbus'
         'openssl' 'pam' 'greetd' 'foot' 'polkit' 'upower' 'pipewire' 'pipewire-audio' 'pipewire-pulse' 'wireplumber' 'libpulse'
         'mpv' 'ffmpeg' 'networkmanager' 'bluez' 'bluez-utils' 'util-linux' 'xdg-utils' 'sdl3' 'libarchive'
         'xdg-desktop-portal' 'xdg-desktop-portal-wlr' 'xdg-desktop-portal-gtk'
         'noto-fonts-cjk' 'ttf-jetbrains-mono-nerd' 'ttf-nerd-fonts-symbols' 'hicolor-icon-theme' 'adwaita-icon-theme' 'zsh')
makedepends=('git' 'clang' 'llvm' 'pkgconf' 'wayland-protocols' 'odin')
optdepends=('yt-dlp: 作戦空間・都市のライブカメラとニュースの生配信'
            'fastfetch: 端末のシステム情報'
            'wlr-randr: 画面の設定'
            'libva-mesa-driver: 動画のハードウェア復号'
            'gvfs: ファイルマネージャのゴミ箱・ネットワーク'
            'fcitx5-mozc: 日本語入力')
provides=('ame-shell')
conflicts=('ame-shell')
install=ame-shell.install
backup=('etc/pam.d/ame-shell' 'etc/pam.d/ame-greetd')
source=("SeoritsuOS::git+https://github.com/TatsuyaM2667/SeoritsuOS.git"
        "https://ziglang.org/download/0.13.0/zig-linux-x86_64-0.13.0.tar.xz")
sha256sums=('SKIP'
            'd45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea')

_zig() { "$srcdir/zig-linux-x86_64-0.13.0/zig" "$@" --global-cache-dir "$srcdir/zig-cache"; }

pkgver() {
    cd "$srcdir/SeoritsuOS"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/SeoritsuOS"
    # build.zig.zon の部品(ame-senju など)は、ネットが要るのでここで先に取る
    _zig build --fetch
}

build() {
    cd "$srcdir/SeoritsuOS"
    _zig build -Doptimize=ReleaseFast
}

check() {
    cd "$srcdir/SeoritsuOS"
    _zig build test
}

package() {
    cd "$srcdir/SeoritsuOS"
    # インストーラと同じ置き方(記録つき)。--destdir なのでグループ・サービス・ログイン画面の設定はしない(ame-shell.install が案内する)
    # AME_UHOME: 作る人のホームにある River 0.5・ghostty を入れない(River は公式の river を使う)
    AME_UHOME="$srcdir/nohome" sh session/install-session.sh --prefix /usr --destdir "$pkgdir" --no-setup
    # 記録は install-session.sh --uninstall 用。パッケージでは pacman が受け持つので入れない
    rm -f "$pkgdir/usr/share/ame-shell/installed-files"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    # ログイン画面の設定(ame-shell.install が案内する)。パッケージには root の設定を入れないので、人が後から実行する
    install -Dm755 scripts/greeter-setup.sh "$pkgdir/usr/share/ame-shell/greeter-setup.sh"
}
