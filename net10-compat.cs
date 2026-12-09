// Adds .NET 11 overloads that Dev Proxy uses, to build on .NET 10.
namespace System;

internal static class Net10Compat
{
    public static bool StartsWith(this string s, char value, StringComparison comparison) =>
        s.StartsWith(value.ToString(), comparison);

    public static bool EndsWith(this string s, char value, StringComparison comparison) =>
        s.EndsWith(value.ToString(), comparison);

    public static int IndexOf(this string s, char value, int startIndex, StringComparison comparison) =>
        s.IndexOf(value.ToString(), startIndex, comparison);

    public static int LastIndexOf(this string s, char value, StringComparison comparison) =>
        s.LastIndexOf(value.ToString(), comparison);

    public static Threading.Tasks.Task WriteLineAsync(
        this IO.TextWriter writer, string? value, Threading.CancellationToken cancellationToken) =>
        writer.WriteLineAsync(value.AsMemory(), cancellationToken);
}
