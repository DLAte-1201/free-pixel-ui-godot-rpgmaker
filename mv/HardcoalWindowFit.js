//=============================================================================
// HardcoalWindowFit.js
//=============================================================================

/*:
 * @plugindesc v1.1.0 Optional fix for Hardcoal window skins: frame ornaments for supported window sizes (free skins and the Indonesia, Thai and Muertos pack palettes), paper look for Chart and Sumi.
 * @author ReSeorch.AI (Hardcoal Games)
 *
 * @param Fit Ornaments
 * @desc ON: recognised skins keep their lanterns, flags, flowers, bunting and sparkles intact at supported sizes.
 * @type boolean
 * @on ON
 * @off OFF
 * @default true
 *
 * @param Paper Look
 * @desc ON: Chart and Sumi windows use back opacity 255 and no text outline, as in the published previews.
 * @type boolean
 * @on ON
 * @off OFF
 * @default true
 *
 * @help
 * HardcoalWindowFit.js
 *
 * Drop this file into js/plugins/ and switch it on in the Plugin Manager.
 * Nothing else needs to change. The plugin does not touch any image file.
 *
 * What it does
 *   RPG Maker MV draws a window frame from a 48 px middle piece that it
 *   stretches to the window size. On many of our skins that piece carries
 *   lanterns, flags, flowers, bunting or sparkles, which smear when
 *   stretched. With Fit Ornaments ON the plugin redraws the stretched edges
 *   so that every ornament keeps its pixels and its shape, and the rails
 *   between them stay continuous. Each design is measured on its own; edges
 *   that are plain rails are left to the engine. Windows narrower or shorter
 *   than 72 px keep the engine's own frame, and a window that is exactly
 *   96 px wide (or tall) already shows the original piece 1:1, so that
 *   direction is left to the engine too.
 *
 *   The light skins Chart and Sumi are designed for a solid page. With Paper
 *   Look ON their windows use back opacity 255 and no text outline.
 *
 * Which skins it touches
 *   The plugin recognises the released Window.png of these skins by the
 *   pixels of the 192 x 192 sheet.
 *     Frame fit, free skins: muertos-cempasuchil, pasar-malam, thai-night.
 *     Frame fit, Indonesia pack: pantai (rope knots and corner brackets),
 *       rempah (wave), sawah (pennants and smiles).
 *     Frame fit, Thai pack: floating-market (wave band and corner brackets;
 *       the plain top is left to the engine), jasmine-leaf (flowers),
 *       songkran (bunting; only the top changes).
 *     Frame fit, Muertos pack: papel, plata, vela (same flags and sparkles
 *       as cempasuchil).
 *     Paper look: sail-chart, wafu-sumi.
 *   Only fully opaque pixels (alpha 255) are compared. A copy in which any
 *   opaque pixel was changed, or that has another size, is not recognised and
 *   is left exactly as the engine draws it. A copy in which only translucent
 *   pixels were changed (for example the soft back tile) IS still
 *   recognised. Any other Window.png, including the other palettes of our
 *   packs, is left alone. Turn a feature OFF above, or remove the plugin, to
 *   get the engine's default back.
 *
 *   Whole ornaments are repeated and spaced evenly. A few corner pieces carry
 *   a loose bit of an ornament (a flower petal, the end of a bar); where the
 *   layout moves the ornament away, the plugin drops that bit so that no
 *   fragment is left next to a corner. The corner medallions are never
 *   changed. What is left over at the ends of an edge shows the design's own
 *   rail, so the end spacing can differ from the other gaps.
 *
 * Settings
 *   Fit Ornaments  ON / OFF, default ON.
 *   Paper Look     ON / OFF, default ON.
 *
 * Paper Look and windows that change skin
 *   Paper Look raises a window's back opacity only when it still has the
 *   engine default of 192, and sets the text outline of that window to 0.
 *   If a window already has another back opacity (set by your code, or by
 *   its own standardBackOpacity) that value is kept. When a live window
 *   switches from Chart or Sumi to any other skin, the plugin puts back
 *   the opacity and outline width it changed, provided they still hold the
 *   values it set. Windows that never use Chart or Sumi are never touched.
 *   Skins are recognised per window, so several skins can be mixed in one
 *   project.
 *
 * Limits
 *   Made for RPG Maker MV 1.6.1. The skin check reads the pixels of
 *   Window.png through a canvas, which works in the editor playtest, in
 *   desktop builds and on a web server. A browser that opens the game from
 *   a file:// address blocks that read; the plugin then does nothing and
 *   prints one console line.
 *   Frame ornaments are redrawn only for windows whose frame is the
 *   standard 96 x 96 piece of Window.png (every Window_Base window).
 *   Narrow windows show fewer ornaments rather than cropped ones. Below
 *   about 80 px wide the Sawah top pennant is left out, and below 76 px the
 *   Rempah and Songkran tops keep the engine's frame.
 *   Version 1.1.0 changes nothing for the free skins (the three frame-fit
 *   skins and the two paper skins): they behave exactly as in 1.0.0. Fit
 *   Ornaments switches the added skins as well; there is no separate setting.
 *
 * Licence
 *   Part of the free window skins by ReSeorch.AI (Hardcoal Games). Use it in
 *   free or commercial games and modify it for your own project. Do not
 *   sell or re-upload it as an asset. Provided as is, without warranty.
 */

(function () {
    'use strict';

    if (typeof Window === 'undefined' || typeof Window_Base === 'undefined' ||
            typeof Bitmap === 'undefined' || !Window.prototype._refreshFrame) {
        return;
    }

    // ---- settings -------------------------------------------------------

    var pluginName = 'HardcoalWindowFit';
    var script = document.currentScript;
    var fromUrl = script && /([^\/\\]+)\.js(\?.*)?$/.exec(script.src || '');
    if (fromUrl) { pluginName = fromUrl[1]; }
    var params = (typeof PluginManager !== 'undefined' && PluginManager.parameters(pluginName)) || {};
    var fitOn = String(params['Fit Ornaments']) !== 'false';
    var paperOn = String(params['Paper Look']) !== 'false';

    // ---- skin recognition ------------------------------------------------
    // Fingerprint = 32-bit FNV-1a over x, y, r, g, b of every fully opaque
    // pixel of the 192 x 192 sheet, plus the number of such pixels.

    // The first five entries are the free skins (unchanged since 1.0.0). The
    // other nine are the original palettes of the Indonesia, Thai and Muertos
    // packs. Papel, Plata and Vela share the Cempasuchil frame geometry.
    var SKINS = {
        'e2a06507/20636': { name: 'muertos-cempasuchil', fit: fitMuertos },
        '497f1b35/19184': { name: 'pasar-malam', fit: fitPasar },
        'a682d859/18944': { name: 'thai-night', fit: fitThai },
        '6881ce4c/20215': { name: 'sail-chart', paper: true },
        'a1a23fdd/18120': { name: 'wafu-sumi', paper: true },
        'eef1e7a1/20152': { name: 'indonesia-pantai', fit: fitPantai },
        '28ac8911/19368': { name: 'indonesia-rempah', fit: fitRempah },
        '559e5d31/20024': { name: 'indonesia-sawah', fit: fitSawah },
        'da2f1e81/19504': { name: 'thai-floating-market', fit: fitFloatingMarket },
        'ec0469b3/19532': { name: 'thai-jasmine-leaf', fit: fitJasmine },
        '3295e299/19240': { name: 'thai-songkran', fit: fitSongkran },
        'aec358eb/20636': { name: 'muertos-papel', fit: fitMuertos },
        '06b1f60f/20636': { name: 'muertos-plata', fit: fitMuertos },
        'ba06975b/20636': { name: 'muertos-vela', fit: fitMuertos }
    };

    var known = typeof WeakMap === 'function' ? new WeakMap() : null;
    var warned = false;

    function fingerprint(bitmap) {
        if (bitmap.width !== 192 || bitmap.height !== 192) { return ''; }
        var data = bitmap.context.getImageData(0, 0, 192, 192).data;
        var hash = 0x811c9dc5 >>> 0;
        var count = 0;
        for (var i = 0; i < 36864; i++) {
            var o = i * 4;
            if (data[o + 3] !== 255) { continue; }
            count++;
            hash = Math.imul(hash ^ (i % 192), 16777619) >>> 0;
            hash = Math.imul(hash ^ ((i / 192) | 0), 16777619) >>> 0;
            hash = Math.imul(hash ^ data[o], 16777619) >>> 0;
            hash = Math.imul(hash ^ data[o + 1], 16777619) >>> 0;
            hash = Math.imul(hash ^ data[o + 2], 16777619) >>> 0;
        }
        return ('00000000' + hash.toString(16)).slice(-8) + '/' + count;
    }

    // Returns the skin entry for a loaded Window.png bitmap, or null.
    function profileOf(bitmap) {
        if (!bitmap || !bitmap.isReady()) { return null; }
        if (known && known.has(bitmap)) { return known.get(bitmap); }
        var profile = null;
        try {
            profile = SKINS[fingerprint(bitmap)] || null;
        } catch (e) {
            if (!warned) {
                warned = true;
                console.warn('[' + pluginName + '] Window.png cannot be read here (file:// pages block canvas reads). Window frames stay as the engine draws them.');
            }
        }
        if (known) { known.set(bitmap, profile); }
        return profile;
    }

    window.HardcoalWindowFit = {
        version: '1.1.0',
        identify: function (bitmap) {
            var profile = profileOf(bitmap);
            return profile ? profile.name : null;
        }
    };

    // ---- drawing helpers -------------------------------------------------
    // All source coordinates are relative to the 96 x 96 frame piece, which
    // starts at x = 96 on the sheet. Every copy is 1:1 or a stretch of a
    // single source line, with smoothing off, so pixels stay sharp.

    function Painter(bitmap, skin) {
        this.bmp = bitmap;
        this.skin = skin;
        this.ctx = bitmap.context;
        this.smooth = this.ctx.imageSmoothingEnabled;
        this.ctx.imageSmoothingEnabled = false;
    }
    Painter.prototype.end = function () {
        this.ctx.imageSmoothingEnabled = this.smooth;
    };
    Painter.prototype.clear = function (x, y, w, h) {
        if (w > 0 && h > 0) { this.bmp.clearRect(x, y, w, h); }
    };
    Painter.prototype.copy = function (sx, sy, sw, sh, dx, dy) {
        this.bmp.blt(this.skin, 96 + sx, sy, sw, sh, dx, dy, sw, sh);
    };
    // One source column (height sh) repeated over dw columns.
    Painter.prototype.columnFill = function (sx, sy, sh, dx, dy, dw) {
        if (dw > 0) { this.bmp.blt(this.skin, 96 + sx, sy, 1, sh, dx, dy, dw, sh); }
    };
    // One source row (width sw) repeated over dh rows.
    Painter.prototype.rowFill = function (sx, sy, sw, dx, dy, dh) {
        if (dh > 0) { this.bmp.blt(this.skin, 96 + sx, sy, sw, 1, dx, dy, sw, dh); }
    };
    Painter.prototype.mirror = function (sx, sy, sw, sh, dx, dy) {
        var tmp = new Bitmap(sw, sh);
        var c = tmp.context;
        c.imageSmoothingEnabled = false;
        c.translate(sw, 0);
        c.scale(-1, 1);
        c.drawImage(this.skin.canvas, 96 + sx, sy, sw, sh, 0, 0, sw, sh);
        this.bmp.blt(tmp, 0, 0, sw, sh, dx, dy);
    };

    // Clear the target first, then copy 1:1, so that transparent notches of an
    // ornament stay transparent instead of showing the rail underneath.
    Painter.prototype.put = function (sx, sy, sw, sh, dx, dy) {
        this.clear(dx, dy, sw, sh);
        this.copy(sx, sy, sw, sh, dx, dy);
    };

    // How many whole units of width w fit into a span of u px when the
    // original art has one unit per `pitch` px of the 48 px source edge.
    function unitCount(u, pitch, w) {
        return Math.max(0, Math.min(Math.floor(u / w), Math.round(u / pitch)));
    }

    // Left edges of n units of width w with equal gaps inside [lo, hi). The
    // list is mirrored around the middle so the edge reads symmetrically.
    function spread(n, lo, hi, w) {
        var out = [];
        for (var j = 0; j < n; j++) {
            out[j] = 2 * j < n ? lo + Math.round((j + 0.5) * (hi - lo) / n - w / 2)
                               : lo + hi - w - out[n - 1 - j];
        }
        return out;
    }

    // Centres of the sparkles that sit between the two corner sparkles on a
    // Muertos edge. The corner sparkles are fixed at 1 and span + 1 (measured
    // from the start of the stretched span). The gaps are equal, and the list
    // is mirrored around the middle so the edge reads symmetrically.
    function sparkleCentres(span) {
        var k = Math.max(1, Math.round(span / 24));
        var out = [];
        for (var j = 1; j < k; j++) {
            out.push(j * 2 <= k ? 1 + Math.round(j * span / k)
                                : span + 2 - (1 + Math.round((k - j) * span / k)));
        }
        return out;
    }

    // ---- Muertos (Dia de Muertos): papel picado on top, sparkles elsewhere ----

    function fitMuertos(p, W, H) {
        var M = W - 48, N = H - 48, i, c, centres;

        // Top: rail, then whole flags (24 px each, orange / pink), centred.
        p.clear(24, 0, M, 24);
        p.columnFill(24, 0, 4, 24, 0, M);
        var flags = Math.floor(M / 24);
        var left = Math.floor((M - flags * 24) / 2);
        for (i = 0; i < flags; i++) {
            p.copy(24 + (i % 2) * 24, 0, 24, 20, 24 + left + i * 24, 0);
        }

        // Bottom: band, end pieces of the corner sparkles, whole sparkles between.
        var by = H - 24;
        p.clear(24, by, M, 24);
        p.columnFill(34, 72, 24, 24, by, M);
        p.copy(24, 72, 4, 24, 24, by);
        p.copy(70, 72, 2, 24, 24 + M - 2, by);
        centres = sparkleCentres(M);
        for (i = 0; i < centres.length; i++) {
            p.copy(46, 72, 6, 24, 24 + centres[i] - 3, by);
        }

        // Left and right: same idea, running down.
        var sides = [0, 72];
        for (var s = 0; s < 2; s++) {
            var sx = sides[s];
            var dx = s === 0 ? 0 : W - 24;
            p.clear(dx, 24, 24, N);
            p.rowFill(sx, 36, 24, dx, 24, N);
            p.copy(sx, 24, 24, 6, dx, 24);
            p.copy(sx, 68, 24, 4, dx, 24 + N - 4);
            centres = sparkleCentres(N);
            for (i = 0; i < centres.length; i++) {
                p.copy(sx, 44, 24, 10, dx, 24 + centres[i] - 5);
            }
        }
    }

    // ---- Pasar Malam: lantern string on top, plain rails elsewhere ----

    function fitPasar(p, W) {
        var M = W - 48;
        // Top: rail, then whole 48 px tiles (lantern, pendant, lantern), centred.
        p.clear(24, 0, M, 24);
        p.columnFill(40, 0, 8, 24, 0, M);
        var tiles = Math.floor(M / 48);
        var left = Math.floor((M - tiles * 48) / 2);
        for (var i = 0; i < tiles; i++) {
            p.copy(24, 0, 48, 24, 24 + left + i * 48, 0);
        }
    }

    // ---- Thai Night: lantern beam on top, plain rails elsewhere ----

    function fitThai(p, W) {
        var M = W - 48;
        p.clear(24, 0, M, 24);
        // Beam and rail from a plain stretch of the middle.
        p.columnFill(36, 0, 12, 24, 0, M);
        // The yellow lantern next to the left corner, and its mirror image
        // next to the right corner (two columns reach into that corner).
        p.copy(24, 0, 10, 24, 24, 0);
        p.mirror(22, 0, 12, 24, W - 34, 0);
        // Pink lanterns between them, evenly spaced, one pitch of about 48 px.
        var span = M - 20;
        var count = Math.floor(span / 48);
        var half = Math.ceil(count / 2);
        var lefts = [];
        for (var i = 0; i < count; i++) {
            lefts[i] = i < half ? Math.round(34 + span * (i + 0.5) / count - 7)
                                : W - 14 - lefts[count - 1 - i];
        }
        for (i = 0; i < count; i++) {
            p.copy(52, 8, 14, 16, lefts[i], 8);
            p.copy(56, 4, 6, 4, lefts[i] + 4, 4);
        }
    }

    // ---- Indonesia and Thai pack palettes (added in 1.1.0) ----------------
    // Each paid design is measured separately. An edge is left to the engine
    // when it is plain, and when its stretch factor is exactly 1 (a 96 px
    // wide or tall window draws the original piece 1:1 already).

    // Pantai: plank with rope knots; sheen caps at the ends; the side rails
    // end in a diagonal bracket that belongs to the bottom corner.
    function fitPantai(p, W, H) {
        var M = W - 48, N = H - 48, by = H - 24, xs, i;
        if (M !== 48) {
            p.clear(24, 0, M, 24);
            p.columnFill(54, 0, 24, 24, 0, M);
            p.copy(24, 0, 12, 24, 24, 0);
            xs = spread(unitCount(M - 12, 48, 12), 36, 24 + M, 12);
            for (i = 0; i < xs.length; i++) { p.put(36, 0, 12, 24, xs[i], 0); }

            p.clear(24, by, M, 24);
            p.columnFill(54, 72, 24, 24, by, M);
            p.copy(24, 72, 12, 24, 24, by);
            p.copy(60, 72, 12, 24, 24 + M - 12, by);
            xs = spread(unitCount(M - 24, 48, 12), 36, 24 + M - 12, 12);
            for (i = 0; i < xs.length; i++) { p.put(36, 72, 12, 24, xs[i], by); }
        }
        if (N !== 48) {
            p.clear(0, 24, 24, N);
            p.rowFill(0, 40, 24, 0, 24, N);
            p.copy(0, 64, 24, 8, 0, 24 + N - 8);
            p.clear(W - 24, 24, 24, N);
            p.rowFill(72, 40, 24, W - 24, 24, N);
            p.copy(72, 60, 24, 12, W - 24, 24 + N - 12);
        }
    }

    // Rempah: a 24 px wave on a plank, repeated whole and centred; a 4 px end
    // piece stays at the right corner. The side rails are plain.
    function fitRempah(p, W, H) {
        var M = W - 48;
        if (M === 48 || M < 28) { return; }
        var n = Math.floor((M - 4) / 24);
        var lead = 2 * Math.floor((M - 4 - n * 24) / 4);
        for (var e = 0; e < 2; e++) {
            var sy = e ? 72 : 0, dy = e ? H - 24 : 0;
            p.clear(24, dy, M, 24);
            p.columnFill(40, sy, 24, 24, dy, M);
            for (var i = 0; i < n; i++) { p.copy(24, sy, 24, 24, 24 + lead + i * 24, dy); }
            p.copy(68, sy, 4, 24, 24 + M - 4, dy);
        }
    }

    // Sawah: a pennant with two notches on top, a smile on the bottom, each
    // repeated whole on a plain rail. The bottom-left corner piece carries the
    // loose start of the first smile (a bar end and a dot, 2 px wide); it is
    // replaced by rail, so that no orphan stays when the smiles move. The side
    // rails are plain.
    function fitSawah(p, W, H) {
        var M = W - 48, by = H - 24, xs, i;
        if (M === 48) { return; }
        p.clear(24, 0, M, 24);
        p.columnFill(30, 0, 24, 24, 0, M);
        xs = spread(unitCount(M, 48, 32), 24, 24 + M, 32);
        for (i = 0; i < xs.length; i++) { p.put(38, 0, 32, 24, xs[i], 0); }
        p.clear(24, by, M, 24);
        p.columnFill(54, 72, 24, 24, by, M);
        p.columnFill(54, 82, 6, 22, H - 14, 2);
        xs = spread(unitCount(M, 48, 24), 24, 24 + M, 24);
        for (i = 0; i < xs.length; i++) { p.put(24, 72, 24, 24, xs[i], by); }
    }

    // Floating Market: the top is plain plank grain (left to the engine). The
    // bottom is a continuous wave band with one boat-like bar (source x 38 to
    // 55); it repeats at its own 48 px width and the two ends take the
    // matching end pieces of the band, cut only where the bar is not touched.
    // The side rails end in a bracket that belongs to the bottom corner.
    function fitFloatingMarket(p, W, H) {
        var M = W - 48, N = H - 48, by = H - 24, i;
        if (M !== 48) {
            var n = Math.floor(M / 48), r = M - n * 48, r1, r2;
            if (r >= 34) {
                r1 = 34;
                r2 = r - 34;
            } else {
                r1 = Math.min(16, Math.max(r - 14, 2 * (r >> 2)));
                r2 = Math.min(14, r - r1);
            }
            var extra = r - r1 - r2;   // 0 to 3 px, repeats the last column of the head piece
            p.clear(24, by, M, 24);
            if (r1) { p.copy(72 - r1, 72, r1, 24, 24, by); }
            for (i = 0; i < n; i++) { p.copy(24, 72, 48, 24, 24 + r1 + i * 48, by); }
            if (r2) { p.copy(24, 72, r2, 24, 24 + r1 + n * 48, by); }
            if (extra) { p.columnFill(24 + Math.max(r2, 1) - 1, 72, 24, 24 + r1 + n * 48 + r2, by, extra); }
        }
        if (N !== 48) {
            p.clear(0, 24, 24, N);
            p.rowFill(0, 40, 24, 0, 24, N);
            p.copy(0, 62, 24, 10, 0, 24 + N - 10);
            p.clear(W - 24, 24, 24, N);
            p.rowFill(72, 40, 24, W - 24, 24, N);
            p.copy(72, 62, 24, 10, W - 24, 24 + N - 10);
        }
    }

    // Jasmine Leaf: flowers on a vine. A flower reaches 2 px into the 16 px
    // period before it, so the repeated unit starts there (source x 38), and
    // every flower stays whole. On the sides a unit starts and ends on the
    // bare stem (source rows 34 to 53). What is left over at the ends shows
    // the bare vine or stem.
    function fitJasmine(p, W, H) {
        var M = W - 48, N = H - 48, by = H - 24, i, n, lead;
        if (M !== 48) {
            n = Math.floor(M / 16);
            lead = 2 * Math.floor((M - n * 16) / 4);
            // The corner pieces carry the start (left) and the end (right) of a
            // flower, 2 px wide each. Whole flowers do not need them: drop them.
            p.clear(22, 6, 2, 10);
            p.clear(W - 24, 6, 2, 10);
            p.clear(22, H - 16, 2, 10);
            p.clear(W - 24, H - 16, 2, 10);
            p.clear(24, 0, M, 24);
            p.columnFill(38, 0, 6, 24, 0, M);
            for (i = 0; i < n; i++) { p.put(38, 0, 16, 24, 24 + lead + i * 16, 0); }
            p.clear(24, by, M, 24);
            p.columnFill(38, 90, 6, 24, H - 6, M);
            for (i = 0; i < n; i++) { p.put(38, 72, 16, 24, 24 + lead + i * 16, by); }
        }
        if (N !== 48) {
            n = Math.floor(N / 20);
            lead = 2 * Math.floor((N - n * 20) / 4);
            p.clear(0, 24, 24, N);
            p.rowFill(0, 34, 8, 0, 24, N);
            p.clear(W - 24, 24, 24, N);
            p.rowFill(88, 34, 8, W - 8, 24, N);
            for (i = 0; i < n; i++) {
                p.put(0, 34, 24, 20, 0, 24 + lead + i * 20);
                p.put(72, 34, 24, 20, W - 24, 24 + lead + i * 20);
            }
        }
    }

    // Songkran: bunting of 20 px swags in two alternating colours, as in the
    // original (a 4 px piece of the neighbouring swag at each end). A rest
    // that does not make a whole swag becomes a flat end next to the corner.
    // The other edges are plain.
    function fitSongkran(p, W) {
        var M = W - 48;
        if (M === 48 || M < 28) { return; }
        var n = Math.floor((M - 8) / 20), r = M - 8 - n * 20;
        var r1 = 2 * Math.floor(r / 4), r2 = r - r1, x = 24 + r1, capX = n % 2 ? 48 : 68;
        p.clear(24, 0, M, 24);
        p.columnFill(24, 0, 24, 24, 0, r1);
        p.copy(24, 0, 4, 24, x, 0);
        x += 4;
        for (var i = 0; i < n; i++, x += 20) { p.copy(i % 2 ? 48 : 28, 0, 20, 24, x, 0); }
        p.copy(capX, 0, 4, 24, x, 0);
        p.columnFill(capX + 3, 0, 24, x + 4, 0, r2);
    }

    // ---- hook: frame ----------------------------------------------------

    var baseRefreshFrame = Window.prototype._refreshFrame;
    Window.prototype._refreshFrame = function () {
        baseRefreshFrame.call(this);
        if (!fitOn) { return; }
        var skin = this._windowskin;
        var profile = profileOf(skin);
        var bitmap = this._windowFrameSprite && this._windowFrameSprite.bitmap;
        if (!profile || !profile.fit || !bitmap || this._width < 72 || this._height < 72) { return; }
        var painter = new Painter(bitmap, skin);
        try {
            profile.fit(painter, this._width, this._height);
        } finally {
            painter.end();
        }
    };

    // ---- hook: paper look ------------------------------------------------

    function isPaper(win) {
        var profile = paperOn && win && profileOf(win._windowskin);
        return !!(profile && profile.paper);
    }

    // What the plugin changed on a window, so that it can be put back.
    var ENGINE_BACK = 192;
    function state(win) {
        return win._hwfPaper || (win._hwfPaper = { back: null, outline: null });
    }
    function zeroOutline(win) {
        if (win.contents && win.contents.outlineWidth !== 0) {
            state(win).outline = win.contents.outlineWidth;
            win.contents.outlineWidth = 0;
        }
    }

    var baseBackOpacity = Window_Base.prototype.standardBackOpacity;
    Window_Base.prototype.standardBackOpacity = function () {
        var value = baseBackOpacity.call(this);
        if (value === ENGINE_BACK && isPaper(this)) {
            state(this).back = value;
            return 255;
        }
        return value;
    };

    var baseResetFont = Window_Base.prototype.resetFontSettings;
    Window_Base.prototype.resetFontSettings = function () {
        baseResetFont.call(this);
        if (isPaper(this)) { zeroOutline(this); }
    };

    // Runs whenever a window's skin finished loading, also on a live skin change.
    if (Window.prototype._onWindowskinLoad) {
        var baseSkinLoad = Window.prototype._onWindowskinLoad;
        Window.prototype._onWindowskinLoad = function () {
            baseSkinLoad.call(this);
            var st = this._hwfPaper;
            if (isPaper(this)) {
                if (this.backOpacity === ENGINE_BACK) {
                    state(this).back = ENGINE_BACK;
                    this.backOpacity = 255;
                }
                zeroOutline(this);
            } else if (st) {
                if (st.back !== null && this.backOpacity === 255) { this.backOpacity = st.back; }
                if (st.outline !== null && this.contents && this.contents.outlineWidth === 0) {
                    this.contents.outlineWidth = st.outline;
                }
                this._hwfPaper = null;
            }
        };
    }
})();
