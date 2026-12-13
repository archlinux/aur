# Maintainer: archelinux maintainers (https://github.com/archelinux/archelinux/issues)
pkgbase=arche-tui-stack
pkgname=(arche-tui-stack arche-workspace-defaults arche-neovim-parsers)
pkgver=2.0.0
pkgrel=51
pkgdesc='Terminal development, Neovim and Litho Dark Sway desktop'
arch=('x86_64')
options=(!debug)
url='https://github.com/archelinux/archelinux'
license=('GPL-3.0-only')
_full_deps=('git' 'paru' 'unzip' 'gcc' 'tree-sitter-cli' 'tmux' 'foot' 'fzf' 'zoxide' 'direnv' 'ripgrep' 'fd' 'bat' 'git-delta' 'lazygit' 'jq' 'yq' 'eza' 'zsh' 'neovim' 'lua-language-server' 'rust-analyzer' 'basedpyright' 'go' 'gopls' 'tree-sitter-lua' 'tree-sitter-c' 'tree-sitter-vim' 'tree-sitter-vimdoc' 'tree-sitter-query' 'tree-sitter-python' 'tree-sitter-rust' 'grim' 'slurp' 'wl-clipboard' 'xclip' 'sway' 'swaybg' 'librsvg' 'swayidle' 'swaylock' 'xorg-xwayland' 'waybar' 'xdg-desktop-portal-wlr' 'xdg-desktop-portal-gtk' 'python' 'iproute2' 'fuzzel' 'mako' 'ttf-jetbrains-mono-nerd' 'ttf-nerd-fonts-symbols-mono' 'noto-fonts' 'noto-fonts-emoji' 'brightnessctl' 'wireplumber' 'playerctl' 'wiremix' 'bluez' 'bluez-utils' 'android-tools' 'android-udev' 'libmtp' 'fastfetch' 'pipewire' 'pipewire-pulse' 'pipewire-alsa')
makedepends=("${_full_deps[@]}" github-cli xdg-utils less)
source=('arche-mtp.c::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/arche-mtp.c'
        'arche-logo.svg::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/assets/arche-logo.svg'
        'foot.ini::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/foot/foot.ini'
        'twin-blades.jpg::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/twin-blades.jpg'
        'desktop-20::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/bin/arche-defaults'
        'desktop-12::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/sway/config'
        'desktop-11::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/doc/arche-tui-stack/UPSTREAM'
        'desktop-10::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/doc/arche-tui-stack/LICENSE.okubax'
        'desktop-9::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/start-sway.sh'
        'desktop-8::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.zprofile'
        'desktop-7::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/waybar/style.css'
        'desktop-6::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/waybar/litho-dark.css'
        'desktop-5::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/waybar/config.jsonc'
        'desktop-4::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/sway/config'
        'desktop-3::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/mako/config'
        'desktop-2::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/fuzzel/fuzzel.ini'
        'desktop-0::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.bash_profile'
        'rust-highlights.scm::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/rust-highlights.scm'
        'python-highlights.scm::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/python-highlights.scm'
        'config-0::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/tmux.conf'
        'config-1::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.bashrc'
        'config-2::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.zshrc'
        'config-4::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/init.lua'
        'nvim-keymaps.lua::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/lua/config/keymaps.lua'
        'nvim-options.lua::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/lua/config/options.lua'
        'nvim-colors.lua::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/lua/plugins/colors.lua'
        'nvim-archevim.lua::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/colors/archevim.lua'
        'nvim-archevim-lualine.lua::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/lua/lualine/themes/archevim.lua'
        'nvim-workspace.lua::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/lua/plugins/workspace.lua'
        'nvim-lock.json::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/airootfs/etc/skel/.config/nvim/lazy-lock.json'
        'waybar-status::https://raw.githubusercontent.com/archelinux/arch-tools/v2.0.1/bin/arche-waybar-status'
        'first-session.md::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/docs/first-session.md'
        'arche-first-session.desktop::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/arche-first-session.desktop'
        'go-highlights.scm::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/go-highlights.scm'
        'tree-sitter-go-0.25.0.tar.gz::https://codeload.github.com/tree-sitter/tree-sitter-go/tar.gz/refs/tags/v0.25.0'
        'yazi-keymap.toml::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/yazi/keymap.toml'
        'yazi-theme.toml::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-tui-stack/files/usr/share/arche/skel/.config/yazi/theme.toml'
        'yazi-plugins-1ef5fe02a6122f8f3bb47a41056aab3f4b8598bf.tar.gz::https://codeload.github.com/yazi-rs/plugins/tar.gz/1ef5fe02a6122f8f3bb47a41056aab3f4b8598bf')
sha256sums=('14fd49144009e9670996c18a66ed65c89086d1ba1a212f50293499c3ace2e2ae' 'c068d88bea628c5b87518794089388ea045ceee9b4d6f256fb5b69f9ebb250a2' '89fd4a09a020614da8e4406b6a61824fac51d4b8f0695596a6a3a0686ceb539f' '788b84d8e441b5565fa375617c4170909513ac76ea0e3ec56a612aa3aa066be2' '9c7490975b14071e2b8ba8f325697b4a718b318170034eee09cedc5b1ae1d28e' '66b779b42b38ca02eb1a60812f89d431793a9ff98afedd14dd80f630ada4d51f' 'c8af6f5027154aa67cd8e69ea1ba0d791ab57b93b1d7031d9c1693b5b304970e' '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986' 'edee6d45d489af47d496a6a74f88a55654e63c27333e1744eba451e9081ba192' 'fe75d6bdeefc32d9139d06aee0833d72b792e903e33e65d1e5cadf702cb5fbb1' '50bd0c6b0779a6c4df706b6c8961eb32657270e7072e064c577514b83d7d6c17' '2c7df2fe15e0611be551058818237fd5802feec4f0a5f89f57c389b0d05e1a5a' '8d017923e7a81ffdb12ec0e1d90b0accecb0a406e03b476577d05d130acf5287' '8330e8cf953278a2571b32e819eac0ef69cd92a3dc487ab157a5745caa3a10be' 'd0fc4d283886c5416fc0594cb9659aea507d1d155c17a60f9c79c982236b6419' '29bb9c3b31069fc26dedf128a866d6258cfe020daf5c7888c539864007b9feea' '9b132c3c1e444abb2220615c94a19020e5d099907a74b4e89c1066422509949a' '96826d06f0721679f6507b958c7caae521cb07f1d865762155baf15167c72d66' '4ab00316edf9fc903ed794d293841891364973e52065513fdb74a9dc48e93a4c' '6f63638c8f9ce3eb9a4b5b4bbb459635d99b7a0c1a90ca42ddf45a4b8d73b7fd' '817616e1216ff50d86ff91f7399da35ecd72450ce8a2befc328c4f573d7b882d' '26d1368c846bfd1b6d7a1c35e7ec696f3daa4051c8de26dcdc1b767531c6368e' 'f8f86ec97eb5d30d6e1879e7fb2eb5971360d2f3ee76b0ba72cb01708edb37c5' '739409224e37137e116af26c245a871dd8609a1155af1128e28062e93bcc6ee6' '50ffe68179190f8b2ba2ede2be8231a5b1d9f9dad882bc34b644f3a443c94a39' '7361af4d0fe6e545bf4dda29318c26a1332bff801c29b9eec9d36ddd6bb425c4' 'd062fe8b368d52836855bc8180761bca05a2f423d9e5fdb33a824378820f013a' '50c8b97872c9fca42b9f4d59e715998f18b5418d9734c32a2937f137465d58aa' '08e2099eb08deff305c4833e6d2c9f9b06566831f906f44466b7980e525062a4' '8eec615fcf6f4a66bcd61f6547c5e223b990330bb3ad2d4b4e588d05df339d30' 'cf3ad728ab1c1a5dd126ff44124dd6a12a576082844fe6bafca0a68943892f30' '48b08f62a099381c37b4f130ebd18ba32b506527adf94b1a68600beaa087fd46' '75deaa54ede89d9afd0c488ce9947476308f884ffb39febca7872e05aee157e3' '975f16960459bd5503758b8c9c92deba6b36e7b0366212411c930d3ea9caf9a7' '2dc241b97872c53195e01b86542b411a3c1a6201d9c946c78d5c60c063bba1ef' '7259020b23da8802c8ebabeaa8b14e4f51bac29970573d48b3e53badb69fea49' 'fd2753e6cd811aa999154af2758eb12569e0cb396fa133a0afd709b62cfb81d5' 'f2808f0ff5851cde839c3f36a3e038647449ad102b1c97b9b775a0670f186038')
_yazi_plugins_commit=1ef5fe02a6122f8f3bb47a41056aab3f4b8598bf
backup=('etc/tmux.conf')
build() {
  # Use the toolchain flags supplied by makepkg.
  # shellcheck disable=SC2086
  cc $CFLAGS $CPPFLAGS $LDFLAGS -fPIC -shared -I "$srcdir/tree-sitter-go-0.25.0/src" \
    -o "$srcdir/go.so" "$srcdir/tree-sitter-go-0.25.0/src/parser.c"
  # shellcheck disable=SC2086
  cc $CFLAGS $CPPFLAGS $LDFLAGS -o "$srcdir/arche-mtp" "$srcdir/arche-mtp.c" -lmtp
  for shell in bash zsh; do
    {
      echo 'if command -v zoxide >/dev/null; then'
      zoxide init --cmd cd "$shell"
      echo 'fi'
      echo 'if command -v direnv >/dev/null; then'
      direnv hook "$shell"
      echo 'fi'
    } > "$srcdir/$shell.hooks"
  done
}
package_arche-workspace-defaults() {
  pkgdesc='Arche workspace templates, shell hooks and desktop artwork'
  license=('GPL-3.0-only' 'MIT')
  optdepends=('python: Waybar status indicators' 'iproute2: WireGuard interface detection' 'wiremix: PipeWire mixer' 'bluez-utils: Bluetooth control' 'yazi: Terminal file manager' 'udisks2: Removable drive actions in Yazi')
  depends=('glibc' 'less' 'libmtp')

  install -Dm755 "$srcdir/arche-mtp" "$pkgdir/usr/bin/arche-mtp"
  local mount_plugin="$srcdir/plugins-${_yazi_plugins_commit}/mount.yazi"
  install -Dm644 "$mount_plugin/LICENSE" "$pkgdir/usr/share/licenses/arche-workspace-defaults/mount.yazi"
  install -Dm644 "$srcdir/yazi-keymap.toml" "$pkgdir/usr/share/arche/skel/.config/yazi/keymap.toml"
  install -Dm644 "$srcdir/yazi-theme.toml" "$pkgdir/usr/share/arche/skel/.config/yazi/theme.toml"
  install -Dm644 -t "$pkgdir/usr/share/arche/skel/.config/yazi/plugins/mount.yazi" "$mount_plugin/"*.lua
  install -Dm644 "$srcdir/first-session.md" "$pkgdir/usr/share/doc/arche-workspace-defaults/first-session.md"
  install -Dm644 "$srcdir/arche-first-session.desktop" "$pkgdir/usr/share/applications/arche-first-session.desktop"
  install -Dm755 "$srcdir/waybar-status" "$pkgdir/usr/lib/arche/waybar-status"
  install -Dm644 "$srcdir/arche-logo.svg" "$pkgdir/usr/share/arche/logo.svg"
  install -Dm644 "$srcdir/foot.ini" "$pkgdir/usr/share/arche/skel/.config/foot/foot.ini"
  install -Dm644 "$srcdir/twin-blades.jpg" "$pkgdir/usr/share/arche/twin-blades.jpg"
  install -Dm644 "$srcdir/desktop-11" "$pkgdir/usr/share/doc/arche-tui-stack/UPSTREAM"
  install -Dm644 "$srcdir/desktop-10" "$pkgdir/usr/share/doc/arche-tui-stack/LICENSE.okubax"
  install -Dm644 "$srcdir/desktop-9" "$pkgdir/usr/share/arche/start-sway.sh"
  install -Dm644 "$srcdir/desktop-8" "$pkgdir/usr/share/arche/skel/.zprofile"
  install -Dm644 "$srcdir/desktop-7" "$pkgdir/usr/share/arche/skel/.config/waybar/style.css"
  install -Dm644 "$srcdir/desktop-6" "$pkgdir/usr/share/arche/skel/.config/waybar/litho-dark.css"
  install -Dm644 "$srcdir/desktop-5" "$pkgdir/usr/share/arche/skel/.config/waybar/config.jsonc"
  install -Dm644 "$srcdir/desktop-4" "$pkgdir/usr/share/arche/sway/config"
  install -Dm644 "$srcdir/desktop-12" "$pkgdir/usr/share/arche/skel/.config/sway/config"
  install -Dm755 "$srcdir/desktop-20" "$pkgdir/usr/bin/arche-defaults"
  install -Dm644 "$srcdir/desktop-3" "$pkgdir/usr/share/arche/skel/.config/mako/config"
  install -Dm644 "$srcdir/desktop-2" "$pkgdir/usr/share/arche/skel/.config/fuzzel/fuzzel.ini"
  install -Dm644 "$srcdir/desktop-0" "$pkgdir/usr/share/arche/skel/.bash_profile"
  install -Dm644 "$srcdir/config-0" "$pkgdir/etc/tmux.conf"
  install -Dm644 "$srcdir/config-1" "$pkgdir/usr/share/arche/skel/.bashrc"
  install -Dm644 "$srcdir/config-2" "$pkgdir/usr/share/arche/skel/.zshrc"
  install -Dm644 "$srcdir/config-4" "$pkgdir/usr/share/arche/skel/.config/nvim/init.lua"
  install -Dm644 "$srcdir/nvim-workspace.lua" "$pkgdir/usr/share/arche/skel/.config/nvim/lua/plugins/workspace.lua"
  install -Dm644 "$srcdir/nvim-colors.lua" "$pkgdir/usr/share/arche/skel/.config/nvim/lua/plugins/colors.lua"
  install -Dm644 "$srcdir/nvim-archevim.lua" "$pkgdir/usr/share/arche/skel/.config/nvim/colors/archevim.lua"
  install -Dm644 "$srcdir/nvim-archevim-lualine.lua" "$pkgdir/usr/share/arche/skel/.config/nvim/lua/lualine/themes/archevim.lua"
  install -Dm644 "$srcdir/nvim-options.lua" "$pkgdir/usr/share/arche/skel/.config/nvim/lua/config/options.lua"
  install -Dm644 "$srcdir/nvim-keymaps.lua" "$pkgdir/usr/share/arche/skel/.config/nvim/lua/config/keymaps.lua"
  install -Dm644 "$srcdir/nvim-lock.json" "$pkgdir/usr/share/arche/skel/.config/nvim/lazy-lock.json"
  for shell in bash zsh; do
    install -Dm644 "$srcdir/$shell.hooks" "$pkgdir/usr/share/arche/shell/$shell.sh"
  done
  zsh -fc 'zcompile "$1"' -- "$pkgdir/usr/share/arche/shell/zsh.sh"
}

package_arche-neovim-parsers() {
  pkgdesc='Neovim parsers and highlight queries for Go, Python and Rust'
  license=('GPL-3.0-only' 'MIT')
  depends=(tree-sitter-python tree-sitter-rust)
  backup=()
  install -d "$pkgdir/usr/share/nvim/site/parser"
  install -Dm644 "$srcdir/tree-sitter-go-0.25.0/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/tree-sitter-go"
  install -Dm755 "$srcdir/go.so" "$pkgdir/usr/lib/tree_sitter/go.so"
  ln -s /usr/lib/tree_sitter/go.so "$pkgdir/usr/share/nvim/site/parser/go.so"
  install -Dm644 "$srcdir/go-highlights.scm" "$pkgdir/usr/share/nvim/site/queries/go/highlights.scm"
  for lang in python rust; do
    ln -s "/usr/lib/tree_sitter/$lang.so" "$pkgdir/usr/share/nvim/site/parser/$lang.so"
    install -Dm644 "$srcdir/$lang-highlights.scm" "$pkgdir/usr/share/nvim/site/queries/$lang/highlights.scm"
  done
}

package_arche-tui-stack() {
  depends=(arche-neovim-parsers "arche-workspace-defaults" "${_full_deps[@]}")
  backup=()
}

