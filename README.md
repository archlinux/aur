# iput-cli-bin

AUR package for [iPut](https://github.com/atmosphera-dev/iput) without the
desktop app. It installs the `iput` command and the `iputd` daemon. Packages the prebuilt Linux x86_64 release archive.

Runtime dependencies: Qt 6 Base, libgpod, TagLib, SQLite, FFmpeg, GLib, and UDisks2.
Build dependencies: None beyond Arch base-devel.

Install with `makepkg -si` on Arch Linux.

When changing the recipe, regenerate `.SRCINFO` with `makepkg --printsrcinfo`.
On a fresh clone, install the provided Podman pre-commit hook with
`cp pre-commit.sh .git/hooks/pre-commit`.
