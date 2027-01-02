{
  inputs = {
    nixpkgs = {
      url = "github:NixOS/nixpkgs";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };
  outputs =
    { nixpkgs, ... }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in
    {
      devShells.${system}.default = pkgs.mkShell {
        buildInputs = [
          (pkgs.writeShellScriptBin "makepkg" ''
            exec ${pkgs.pacman}/bin/makepkg --config ${pkgs.pacman}/etc/makepkg.conf "$@"
          '')

          pkgs.pacman
          pkgs.fakeroot

          (pkgs.writeShellApplication {
            name = "gensrcinfo";
            text = ''
              echo "Generating srcinfo..."
              makepkg --printsrcinfo > .SRCINFO
              echo "Done."
            '';
          })
        ];
      };
    };
}
