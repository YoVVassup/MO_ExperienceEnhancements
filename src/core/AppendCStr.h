/* AppendCStr.h - pure buffer-append helper (no game/engine deps). */
#pragma once

/* Append src into dst starting at pos, keeping NUL termination.
 * Returns the new absolute position (clamped to cap-1). */
inline unsigned AppendCStr(char* dst, unsigned pos, const char* src, unsigned cap)
{
    while (*src && pos < cap - 1) dst[pos++] = *src++;
    dst[pos] = 0;
    return pos;
}