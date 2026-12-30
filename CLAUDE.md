# superwhisper

The AUR package for Superwhisper's Linux app. This repo is the AUR's `superwhisper` repo: master is
pushed there as it is. So every file and commit message is public, for good: the AUR refuses rewritten
history. Nothing private goes in.

## Rules

`./validate.sh` checks what it can of these. Run it before a change goes out.

- **The name has no `-bin`.** Arch keeps that suffix for software whose source is available.
  Omarchy's repo has its own `superwhisper-bin`, so this conflicts with it.
- **Superwhisper's files stay as they are,** in `/opt/superwhisper`. What the package needs on top is a
  file of its own.
- **An archive counts only with their signature.** `prepare()` checks it on every computer that builds the
  package. A new release key is a reason to stop and ask, not a line to update.
- **pacman does the updates.** The launcher turns the app's own updater off, and the service and the
  desktop files start the launcher.
- **Nothing starts until someone turns it on.** The package doesn't enable its service.
- **It packages the app, and nothing else.** No configuration of anyone's desktop, and no advice
  on the app's settings. That belongs in people's own files. Our own files here are the launcher and the
  service.
- **It says that it's unofficial,** in the PKGBUILD and at install.
- **`LICENSE` (0BSD) covers the files here, not the app.** So they're written here, not copied from
  Superwhisper's installer.

What the AUR asks: a PKGBUILD in every commit, no subfolders, and a `.SRCINFO` that matches.

## A new version

`./update.sh` moves the package to the newest stable version. It checks both signatures, builds the
package, and shows what changed in Superwhisper. Then:

1. Read the changes. The package follows their `install.sh`, `dependencies.sh` and desktop files by
   hand, so a change there may need one here. Look for new hosts, new files outside the app's own
   folders, and anything that runs as root.
2. Install the build and dictate with it.

A change to the package itself, without a new version, raises `pkgrel`.
