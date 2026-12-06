# unreal-tournament-data-archiveorg

Game data for Unreal Tournament: Game of the Year Edition, unpacked from both
GOTY CD images on archive.org and installed to /opt/unreal-tournament: the
game, and the ChaosUT and Rocket Arena mods from CD 2. Play it with the
native OldUnreal binaries from unreal-tournament-bin.

## Notes

81 of CD 1's maps and all 21 of CD 2's are UZ-compressed. 469e would try to
decompress them into the read-only /opt/unreal-tournament/Maps on first start and fail, so the
build decompresses them with ucc-bin from OldUnreal's 469e Linux patch (the
same step OldUnreal's installer runs). That means the build runs an OldUnreal
binary for the build machine's architecture (x86_64 or aarch64), and the
patch tarballs are build sources of this package.

From CD 2 the package takes what its installer's ChaosUT and Rocket Arena
options copy. The S3TC textures, which the installer leaves off by default and
which would replace CD 1's, are left out.

Rocket Arena and the ChaosUT maps can be hosted for other players as they are.
To use ChaosUT's mutators on other maps, add these lines to
`[Engine.GameEngine]` in the host's `~/.utpg/System/UnrealTournament.ini`
(start the game once to create it), or the other players don't load the mod:

    ServerPackages=ChaosUT
    ServerPackages=UTChaosMap
    ServerPackages=ChaosUTRHUD
    ServerPackages=ChaosUTMiscMuts
