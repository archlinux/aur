// PhasmaMono.dll: speed-ups for Mage Guild's drawing library under Mono.
//
// Phasma draws the screen one character cell at a time with Graphics.DrawString.
// Under Mono every DrawString goes through Pango and costs about 0.2 ms, and the
// main menu's animated background alone redraws about 1,000 cells ten times a
// second, which keeps a CPU core busy. patch-phasma.py points that one call at
// GlyphCache.DrawString instead: each character is drawn once per font and colour
// into a small transparent image, and after that only the image is copied.
//
// Phasma also makes two new SolidBrushes for every cell it sets and never
// disposes them, which leaves Mono's finalizer about 20,000 native brushes a
// second to clean up. BrushCache hands out one shared brush per colour instead;
// patch-phasma.py makes Phasma.Tile use it and never recolour a shared brush.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Imaging;
using System.Reflection;

[assembly: AssemblyVersion("1.0.0.0")]

namespace PhasmaMono
{
    public static class GlyphCache
    {
        const int MaxEntries = 4096;
        static readonly Dictionary<string, Glyph> cache = new Dictionary<string, Glyph>();

        class Glyph
        {
            public Bitmap Image;
            public int Pad;
        }

        // Same arguments as Graphics.DrawString(string, Font, Brush, float, float),
        // with the Graphics first.
        public static void DrawString(Graphics g, string s, Font font, Brush brush, float x, float y)
        {
            SolidBrush solid = brush as SolidBrush;
            if (solid == null || string.IsNullOrEmpty(s) || s.Length > 4)
            {
                g.DrawString(s, font, brush, x, y);
                return;
            }
            if (s.Trim().Length == 0)
                return; // only blanks: nothing to draw

            string key = s + "\u0001" + font.Name + "\u0001" + font.SizeInPoints + "\u0001" +
                         (int)font.Style + "\u0001" + solid.Color.ToArgb();
            Glyph glyph;
            if (!cache.TryGetValue(key, out glyph))
            {
                if (cache.Count >= MaxEntries)
                {
                    foreach (Glyph old in cache.Values)
                        old.Image.Dispose();
                    cache.Clear();
                }
                glyph = Render(s, font, solid.Color, g);
                cache[key] = glyph;
            }
            g.DrawImageUnscaled(glyph.Image, (int)Math.Round(x) - glyph.Pad, (int)Math.Round(y) - glyph.Pad);
        }

        static Glyph Render(string s, Font font, Color color, Graphics target)
        {
            int h = (int)Math.Ceiling(font.GetHeight(target));
            int pad = h / 2 + 2;
            int size = h * (s.Length + 1) + 2 * pad;
            Bitmap image = new Bitmap(size, h + 2 * pad, PixelFormat.Format32bppArgb);
            using (Graphics g = Graphics.FromImage(image))
            using (SolidBrush brush = new SolidBrush(color))
            {
                g.Clear(Color.Transparent);
                g.TextRenderingHint = target.TextRenderingHint;
                g.DrawString(s, font, brush, pad, pad);
            }
            return new Glyph { Image = image, Pad = pad };
        }
    }

    public static class BrushCache
    {
        // Keyed by Color itself, which compares the name as well as the value, so
        // the colour a Tile reports back is exactly the one it was given.
        static readonly Dictionary<Color, SolidBrush> brushes = new Dictionary<Color, SolidBrush>();

        public static SolidBrush Get(Color color)
        {
            SolidBrush brush;
            if (!brushes.TryGetValue(color, out brush))
            {
                brush = new SolidBrush(color);
                brushes[color] = brush;
            }
            return brush;
        }
    }
}
