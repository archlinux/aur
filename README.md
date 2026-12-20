# iput-cli-git

AUR package for [iPut](https://github.com/atmosphera-dev/iput) without the
desktop app. It installs the `iput` command and the `iputd` daemon. Builds from upstream Git HEAD.

Runtime dependencies: Qt 6 Base, libgpod, TagLib, SQLite, FFmpeg, GLib, and UDisks2.
Build dependencies: CMake, Ninja, and Git.

Install with `makepkg -si` on Arch Linux.

When changing the recipe, regenerate `.SRCINFO` with `makepkg --printsrcinfo`.
On a fresh clone, install the provided Podman pre-commit hook with
`cp pre-commit.sh .git/hooks/pre-commit`.
