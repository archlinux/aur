// Saves the window icon embedded in MageGuild.exe as a PNG (used at build time).
using System; using System.Collections; using System.Drawing; using System.Reflection; using System.Resources;
class ExtractIcon {
    static int Main(string[] args) {
        var asm = Assembly.LoadFile(System.IO.Path.GetFullPath(args[0]));
        foreach (var name in asm.GetManifestResourceNames()) {
            if (!name.EndsWith(".resources")) continue;
            using (var reader = new ResourceReader(asm.GetManifestResourceStream(name)))
                foreach (DictionaryEntry e in reader)
                    if (e.Value is Icon) { ((Icon)e.Value).ToBitmap().Save(args[1]); return 0; }
        }
        return 1;
    }
}
