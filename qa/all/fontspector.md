## FontSpector report

fontspector version: 1.9.0






## Check results




<details><summary>[3] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedRegular.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=388,Y=-1.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=388,Y=-1.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=388,Y=-1.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=388,Y=-1.5 (should be at baseline 0?)
* - Oslash (U+00D8): X=36,Y=1 (should be at baseline 0?)
* - Oslash (U+00D8): X=212.5,Y=2 (should be at baseline 0?)
* - Q (U+0051): X=403.5,Y=1 (should be at baseline 0?)
* - Uogonek (U+0172): X=449,Y=2 (should be at baseline 0?)
* - g (U+0067): X=388,Y=-1.5 (should be at baseline 0?)
... and 25 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* trademark (U+2122): from (292.0, 800.0) to (294.0, 800.0) is colinear with segment from (294.0, 800.0) to (296.0, 800.0)
* trademark (U+2122): from (294.0, 800.0) to (296.0, 800.0) is colinear with segment from (296.0, 800.0) to (366.0, 800.0) [code: found-colinear-vectors]
  
  

</div>
</details>


</div>
</details>


<details><summary>[5] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedBlack.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Ccedilla (U+00C7): X=173,Y=-2 (should be at baseline 0?)
* - Ccedilla (U+00C7): X=173,Y=-2 (should be at baseline 0?)
* - Oslash (U+00D8): X=187.5,Y=-2 (should be at baseline 0?)
* - ccedilla (U+00E7): X=173,Y=-2 (should be at baseline 0?)
* - ccedilla (U+00E7): X=173,Y=-2 (should be at baseline 0?)
* - oslash (U+00F8): X=187.5,Y=-2 (should be at baseline 0?)
* - Oslashacute (U+01FE): X=187.5,Y=-2 (should be at baseline 0?)
* - oslashacute (U+01FF): X=187.5,Y=-2 (should be at baseline 0?)
* - uni1E08 (U+1E08): X=173,Y=-2 (should be at baseline 0?)
... and 9 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? (outline_jaggy_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have jaggy segments:

* longs (U+017F): Quad(QuadBez { p0: (336.0, 555.0), p1: (329.0, 563.0), p2: (327.0, 585.0) })/Quad(QuadBez { p0: (327.0, 585.0), p1: (327.0, 569.0), p2: (324.5, 570.5) }) = 5.1944289077348 degrees
* uni1E9B (U+1E9B): Quad(QuadBez { p0: (336.0, 555.0), p1: (329.0, 563.0), p2: (327.0, 585.0) })/Quad(QuadBez { p0: (327.0, 585.0), p1: (327.0, 569.0), p2: (324.5, 570.5) }) = 5.1944289077348 degrees [code: found-jaggy-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check there are no overlapping path segments (overlapping_path_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have overlapping path segments:

* ellipsis (U+2026): Line(Line { p0: (263.0, 46.0), p1: (263.0, 194.0) }) has the same coordinates as a previous segment.
* ellipsis (U+2026): Line(Line { p0: (503.0, 46.0), p1: (503.0, 194.0) }) has the same coordinates as a previous segment. [code: overlapping-path-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? (outline_semi_vertical)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have semi-vertical/semi-horizontal lines:

* M (U+004D): Line(Line { p0: (453.0, 46.0), p1: (450.0, 422.0) }) (angle: 90.46 degrees, expected: 90.00 degrees)
* M (U+004D): Line(Line { p0: (235.0, 422.0), p1: (232.0, 46.0) }) (angle: -90.46 degrees, expected: -90.00 degrees)
* N (U+004E): Line(Line { p0: (381.0, 332.0), p1: (384.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* N (U+004E): Line(Line { p0: (214.0, 468.0), p1: (211.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (381.0, 332.0), p1: (384.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (214.0, 468.0), p1: (211.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (381.0, 332.0), p1: (384.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (214.0, 468.0), p1: (211.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* uni0145 (U+0145): Line(Line { p0: (381.0, 332.0), p1: (384.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
... and 33 others [code: found-semi-vertical]
  
  

</div>
</details>


</div>
</details>


<details><summary>[3] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedSemiBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=385.5,Y=-1.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=385.5,Y=-1.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=385.5,Y=-1.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=385.5,Y=-1.5 (should be at baseline 0?)
* - Oslash (U+00D8): X=215,Y=1.5 (should be at baseline 0?)
* - Uogonek (U+0172): X=449,Y=2 (should be at baseline 0?)
* - g (U+0067): X=385.5,Y=-1.5 (should be at baseline 0?)
* - gbreve (U+011F): X=385.5,Y=-1.5 (should be at baseline 0?)
* - uni0123 (U+0123): X=385.5,Y=-1.5 (should be at baseline 0?)
... and 19 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* Oslash (U+00D8): from (207.0, 528.0) to (207.0, 272.0) is colinear with segment from (207.0, 272.0) to (207.0, 269.0)
* oslash (U+00F8): from (207.0, 528.0) to (207.0, 272.0) is colinear with segment from (207.0, 272.0) to (207.0, 269.0)
* trademark (U+2122): from (291.0, 800.0) to (295.0, 800.0) is colinear with segment from (295.0, 800.0) to (301.0, 800.0)
* trademark (U+2122): from (295.0, 800.0) to (301.0, 800.0) is colinear with segment from (301.0, 800.0) to (385.0, 800.0)
* Oslashacute (U+01FE): from (207.0, 528.0) to (207.0, 272.0) is colinear with segment from (207.0, 272.0) to (207.0, 269.0)
* oslashacute (U+01FF): from (207.0, 528.0) to (207.0, 272.0) is colinear with segment from (207.0, 272.0) to (207.0, 269.0) [code: found-colinear-vectors]
  
  

</div>
</details>


</div>
</details>


<details><summary>[1] /home/runner/work/blocksync/blocksync/fonts/variable</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. (googlefonts/metadata/unreachable_subsetting)</summary>
    <div>








- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/variable/Blocksync[wdth,wght].ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedSemiBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Ccedilla (U+00C7): X=179,Y=-2 (should be at baseline 0?)
* - Ccedilla (U+00C7): X=179,Y=-2 (should be at baseline 0?)
* - Oslash (U+00D8): X=35,Y=2 (should be at baseline 0?)
* - ccedilla (U+00E7): X=179,Y=-2 (should be at baseline 0?)
* - ccedilla (U+00E7): X=179,Y=-2 (should be at baseline 0?)
* - oslash (U+00F8): X=35,Y=2 (should be at baseline 0?)
* - at (U+0040): X=85.5,Y=-1.5 (should be at baseline 0?)
* - Oslashacute (U+01FE): X=35,Y=2 (should be at baseline 0?)
* - oslashacute (U+01FF): X=35,Y=2 (should be at baseline 0?)
... and 10 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Bold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=349,Y=-2.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=349,Y=-2.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=349,Y=-2.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=349,Y=-2.5 (should be at baseline 0?)
* - Uogonek (U+0172): X=412,Y=-1.5 (should be at baseline 0?)
* - g (U+0067): X=349,Y=-2.5 (should be at baseline 0?)
* - gbreve (U+011F): X=349,Y=-2.5 (should be at baseline 0?)
* - uni0123 (U+0123): X=349,Y=-2.5 (should be at baseline 0?)
* - gdotaccent (U+0121): X=349,Y=-2.5 (should be at baseline 0?)
... and 15 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedRegular.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=317,Y=-2 (should be at baseline 0?)
* - Gbreve (U+011E): X=317,Y=-2 (should be at baseline 0?)
* - uni0122 (U+0122): X=317,Y=-2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=317,Y=-2 (should be at baseline 0?)
* - Q (U+0051): X=329,Y=1 (should be at baseline 0?)
* - g (U+0067): X=317,Y=-2 (should be at baseline 0?)
* - gbreve (U+011F): X=317,Y=-2 (should be at baseline 0?)
* - uni0123 (U+0123): X=317,Y=-2 (should be at baseline 0?)
* - gdotaccent (U+0121): X=317,Y=-2 (should be at baseline 0?)
... and 16 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[3] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedMedium.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=387,Y=-1.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=387,Y=-1.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=387,Y=-1.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=387,Y=-1.5 (should be at baseline 0?)
* - Oslash (U+00D8): X=213.5,Y=1.5 (should be at baseline 0?)
* - Uogonek (U+0172): X=449,Y=2 (should be at baseline 0?)
* - g (U+0067): X=387,Y=-1.5 (should be at baseline 0?)
* - gbreve (U+011F): X=387,Y=-1.5 (should be at baseline 0?)
* - uni0123 (U+0123): X=387,Y=-1.5 (should be at baseline 0?)
... and 19 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* trademark (U+2122): from (292.0, 800.0) to (295.0, 800.0) is colinear with segment from (295.0, 800.0) to (299.0, 800.0)
* trademark (U+2122): from (295.0, 800.0) to (299.0, 800.0) is colinear with segment from (299.0, 800.0) to (376.0, 800.0)
* currency (U+00A4): from (422.0, 224.0) to (422.0, 227.0) is colinear with segment from (422.0, 227.0) to (422.0, 249.0) [code: found-colinear-vectors]
  
  

</div>
</details>


</div>
</details>


<details><summary>[4] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExtraBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=362,Y=2.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=362,Y=2.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=362,Y=2.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=362,Y=2.5 (should be at baseline 0?)
* - Oslash (U+00D8): X=409.5,Y=802 (should be at cap-height 800?)
* - Oslash (U+00D8): X=201,Y=-1 (should be at baseline 0?)
* - Uogonek (U+0172): X=410,Y=-2.5 (should be at baseline 0?)
* - g (U+0067): X=362,Y=2.5 (should be at baseline 0?)
* - gbreve (U+011F): X=362,Y=2.5 (should be at baseline 0?)
... and 27 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? (outline_jaggy_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have jaggy segments:

* longs (U+017F): Quad(QuadBez { p0: (383.5, 560.0), p1: (376.0, 568.0), p2: (373.0, 590.0) })/Quad(QuadBez { p0: (373.0, 590.0), p1: (373.0, 582.0), p2: (369.5, 587.0) }) = 7.765166018425354 degrees
* uni1E9B (U+1E9B): Quad(QuadBez { p0: (383.5, 560.0), p1: (376.0, 568.0), p2: (373.0, 590.0) })/Quad(QuadBez { p0: (373.0, 590.0), p1: (373.0, 582.0), p2: (369.5, 587.0) }) = 7.765166018425354 degrees [code: found-jaggy-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? (outline_semi_vertical)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have semi-vertical/semi-horizontal lines:

* K (U+004B): Line(Line { p0: (259.0, 331.0), p1: (260.0, 46.0) }) (angle: -89.80 degrees, expected: -90.00 degrees)
* uni0136 (U+0136): Line(Line { p0: (259.0, 331.0), p1: (260.0, 46.0) }) (angle: -89.80 degrees, expected: -90.00 degrees)
* M (U+004D): Line(Line { p0: (513.0, 46.0), p1: (511.0, 422.0) }) (angle: 90.30 degrees, expected: 90.00 degrees)
* M (U+004D): Line(Line { p0: (232.0, 422.0), p1: (231.0, 46.0) }) (angle: -90.15 degrees, expected: -90.00 degrees)
* N (U+004E): Line(Line { p0: (406.0, 355.0), p1: (408.0, 754.0) }) (angle: 89.71 degrees, expected: 90.00 degrees)
* N (U+004E): Line(Line { p0: (234.0, 446.0), p1: (233.0, 46.0) }) (angle: -90.14 degrees, expected: -90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (406.0, 355.0), p1: (408.0, 754.0) }) (angle: 89.71 degrees, expected: 90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (234.0, 446.0), p1: (233.0, 46.0) }) (angle: -90.14 degrees, expected: -90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (406.0, 355.0), p1: (408.0, 754.0) }) (angle: 89.71 degrees, expected: 90.00 degrees)
... and 43 others [code: found-semi-vertical]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Regular.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=352.5,Y=-2 (should be at baseline 0?)
* - Gbreve (U+011E): X=352.5,Y=-2 (should be at baseline 0?)
* - uni0122 (U+0122): X=352.5,Y=-2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=352.5,Y=-2 (should be at baseline 0?)
* - Q (U+0051): X=366.5,Y=1 (should be at baseline 0?)
* - Uogonek (U+0172): X=412,Y=-1.5 (should be at baseline 0?)
* - g (U+0067): X=352.5,Y=-2 (should be at baseline 0?)
* - gbreve (U+011F): X=352.5,Y=-2 (should be at baseline 0?)
* - uni0123 (U+0123): X=352.5,Y=-2 (should be at baseline 0?)
... and 17 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-SemiBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Ccedilla (U+00C7): X=201,Y=2 (should be at baseline 0?)
* - Ccedilla (U+00C7): X=201,Y=2 (should be at baseline 0?)
* - G (U+0047): X=350,Y=-2.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=350,Y=-2.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=350,Y=-2.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=350,Y=-2.5 (should be at baseline 0?)
* - Uogonek (U+0172): X=412,Y=-1.5 (should be at baseline 0?)
* - ccedilla (U+00E7): X=201,Y=2 (should be at baseline 0?)
* - ccedilla (U+00E7): X=201,Y=2 (should be at baseline 0?)
... and 23 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[5] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedExtraBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Combined length of family and style must not exceed 32 characters. (name/family_and_style_max_length)</summary>
    <div>








- ⚠️ **WARN** Name ID 6 'PostScript Name' exceeds 27 characters (1 characters too long). This has been found to cause problems with PostScript printers, especially on Mac platforms. [code: nameid6-too-long]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Ccedilla (U+00C7): X=174,Y=-1 (should be at baseline 0?)
* - Ccedilla (U+00C7): X=174,Y=-1 (should be at baseline 0?)
* - ccedilla (U+00E7): X=174,Y=-1 (should be at baseline 0?)
* - ccedilla (U+00E7): X=174,Y=-1 (should be at baseline 0?)
* - uni1E08 (U+1E08): X=174,Y=-1 (should be at baseline 0?)
* - uni1E08 (U+1E08): X=174,Y=-1 (should be at baseline 0?)
* - uni1E09 (U+1E09): X=174,Y=-1 (should be at baseline 0?)
* - uni1E09 (U+1E09): X=174,Y=-1 (should be at baseline 0?)
* - uni1EA8 (U+1EA8): X=301,Y=1067 (should be at ascender 1069?)
... and 5 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? (outline_jaggy_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have jaggy segments:

* longs (U+017F): Quad(QuadBez { p0: (338.0, 560.0), p1: (331.0, 568.0), p2: (329.0, 590.0) })/Quad(QuadBez { p0: (329.0, 590.0), p1: (329.0, 582.0), p2: (325.5, 587.0) }) = 5.1944289077348 degrees
* uni1E9B (U+1E9B): Quad(QuadBez { p0: (338.0, 560.0), p1: (331.0, 568.0), p2: (329.0, 590.0) })/Quad(QuadBez { p0: (329.0, 590.0), p1: (329.0, 582.0), p2: (325.5, 587.0) }) = 5.1944289077348 degrees [code: found-jaggy-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? (outline_semi_vertical)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have semi-vertical/semi-horizontal lines:

* K (U+004B): Line(Line { p0: (242.0, 326.0), p1: (243.0, 46.0) }) (angle: -89.80 degrees, expected: -90.00 degrees)
* uni0136 (U+0136): Line(Line { p0: (242.0, 326.0), p1: (243.0, 46.0) }) (angle: -89.80 degrees, expected: -90.00 degrees)
* M (U+004D): Line(Line { p0: (461.0, 46.0), p1: (460.0, 422.0) }) (angle: 90.15 degrees, expected: 90.00 degrees)
* M (U+004D): Line(Line { p0: (226.0, 422.0), p1: (225.0, 46.0) }) (angle: -90.15 degrees, expected: -90.00 degrees)
* N (U+004E): Line(Line { p0: (374.0, 355.0), p1: (375.0, 754.0) }) (angle: 89.86 degrees, expected: 90.00 degrees)
* N (U+004E): Line(Line { p0: (222.0, 446.0), p1: (220.0, 46.0) }) (angle: -90.29 degrees, expected: -90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (374.0, 355.0), p1: (375.0, 754.0) }) (angle: 89.86 degrees, expected: 90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (222.0, 446.0), p1: (220.0, 46.0) }) (angle: -90.29 degrees, expected: -90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (374.0, 355.0), p1: (375.0, 754.0) }) (angle: 89.86 degrees, expected: 90.00 degrees)
... and 43 others [code: found-semi-vertical]
  
  

</div>
</details>


</div>
</details>


<details><summary>[5] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedBlack.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=193.5,Y=2 (should be at baseline 0?)
* - G (U+0047): X=389,Y=2 (should be at baseline 0?)
* - Gbreve (U+011E): X=193.5,Y=2 (should be at baseline 0?)
* - Gbreve (U+011E): X=389,Y=2 (should be at baseline 0?)
* - uni0122 (U+0122): X=193.5,Y=2 (should be at baseline 0?)
* - uni0122 (U+0122): X=389,Y=2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=193.5,Y=2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=389,Y=2 (should be at baseline 0?)
* - S (U+0053): X=203,Y=801.5 (should be at cap-height 800?)
... and 47 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* trademark (U+2122): from (31.0, 800.0) to (290.0, 800.0) is colinear with segment from (290.0, 800.0) to (292.0, 800.0)
* trademark (U+2122): from (290.0, 800.0) to (292.0, 800.0) is colinear with segment from (292.0, 800.0) to (293.0, 800.0)
* trademark (U+2122): from (292.0, 800.0) to (293.0, 800.0) is colinear with segment from (293.0, 800.0) to (419.0, 800.0) [code: found-colinear-vectors]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? (outline_jaggy_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have jaggy segments:

* longs (U+017F): Quad(QuadBez { p0: (427.5, 555.0), p1: (419.0, 563.0), p2: (416.0, 585.0) })/Quad(QuadBez { p0: (416.0, 585.0), p1: (416.0, 569.0), p2: (413.0, 570.5) }) = 7.765166018425354 degrees
* uni1E9B (U+1E9B): Quad(QuadBez { p0: (427.5, 555.0), p1: (419.0, 563.0), p2: (416.0, 585.0) })/Quad(QuadBez { p0: (416.0, 585.0), p1: (416.0, 569.0), p2: (413.0, 570.5) }) = 7.765166018425354 degrees [code: found-jaggy-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? (outline_semi_vertical)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have semi-vertical/semi-horizontal lines:

* M (U+004D): Line(Line { p0: (556.0, 46.0), p1: (553.0, 422.0) }) (angle: 90.46 degrees, expected: 90.00 degrees)
* M (U+004D): Line(Line { p0: (247.0, 422.0), p1: (244.0, 46.0) }) (angle: -90.46 degrees, expected: -90.00 degrees)
* N (U+004E): Line(Line { p0: (432.0, 332.0), p1: (435.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* N (U+004E): Line(Line { p0: (254.0, 468.0), p1: (251.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (432.0, 332.0), p1: (435.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (254.0, 468.0), p1: (251.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (432.0, 332.0), p1: (435.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (254.0, 468.0), p1: (251.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* uni0145 (U+0145): Line(Line { p0: (432.0, 332.0), p1: (435.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
... and 33 others [code: found-semi-vertical]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/variable/Blocksync[wdth,wght].ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=352.5,Y=-2 (should be at baseline 0?)
* - Gbreve (U+011E): X=352.5,Y=-2 (should be at baseline 0?)
* - uni0122 (U+0122): X=352.5,Y=-2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=352.5,Y=-2 (should be at baseline 0?)
* - Q (U+0051): X=366.5,Y=1 (should be at baseline 0?)
* - Uogonek (U+0172): X=412,Y=-1.5 (should be at baseline 0?)
* - g (U+0067): X=352.5,Y=-2 (should be at baseline 0?)
* - gbreve (U+011F): X=352.5,Y=-2 (should be at baseline 0?)
* - uni0123 (U+0123): X=352.5,Y=-2 (should be at baseline 0?)
... and 17 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Ensure Fonts have 'ital' STAT axis. (opentype/STAT/ital_axis)</summary>
    <div>








- ⚠️ **WARN** Static font is missing the 'STAT' table. [code: no-stat-table]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. (googlefonts/metadata/unreachable_subsetting)</summary>
    <div>








- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Black.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Bold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedBlack.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedExtraBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedMedium.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedRegular.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedSemiBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedBlack.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedExtraBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedMedium.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedRegular.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedSemiBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExtraBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Medium.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Regular.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  


- ⚠️ **WARN** /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-SemiBold.ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: canadian-aboriginal, yi
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, math, cherokee, coptic
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: syriac, tai-le, tifinagh, canadian-aboriginal, hebrew, duployan, old-permic, malayalam, math, coptic, todhri
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
... and 6 others

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  

</div>
</details>


</div>
</details>


<details><summary>[3] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Ccedilla (U+00C7): X=176,Y=-1 (should be at baseline 0?)
* - Ccedilla (U+00C7): X=176,Y=-1 (should be at baseline 0?)
* - ccedilla (U+00E7): X=176,Y=-1 (should be at baseline 0?)
* - ccedilla (U+00E7): X=176,Y=-1 (should be at baseline 0?)
* - at (U+0040): X=85.5,Y=-1.5 (should be at baseline 0?)
* - uni1E08 (U+1E08): X=176,Y=-1 (should be at baseline 0?)
* - uni1E08 (U+1E08): X=176,Y=-1 (should be at baseline 0?)
* - uni1E09 (U+1E09): X=176,Y=-1 (should be at baseline 0?)
* - uni1E09 (U+1E09): X=176,Y=-1 (should be at baseline 0?)
... and 6 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* Gstroke (U+01E4): from (330.0, 205.0) to (330.0, 247.0) is colinear with segment from (330.0, 247.0) to (330.0, 251.0)
* gstroke (U+01E5): from (330.0, 205.0) to (330.0, 247.0) is colinear with segment from (330.0, 247.0) to (330.0, 251.0) [code: found-colinear-vectors]
  
  

</div>
</details>


</div>
</details>


<details><summary>[5] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedExtraBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Oslash (U+00D8): X=448,Y=802 (should be at cap-height 800?)
* - Oslash (U+00D8): X=212.5,Y=-1 (should be at baseline 0?)
* - Uogonek (U+0172): X=443.5,Y=-1.5 (should be at baseline 0?)
* - oslash (U+00F8): X=448,Y=802 (should be at cap-height 800?)
* - oslash (U+00F8): X=212.5,Y=-1 (should be at baseline 0?)
* - uogonek (U+0173): X=443.5,Y=-1.5 (should be at baseline 0?)
* - Oslashacute (U+01FE): X=448,Y=802 (should be at cap-height 800?)
* - Oslashacute (U+01FE): X=212.5,Y=-1 (should be at baseline 0?)
* - oslashacute (U+01FF): X=448,Y=802 (should be at cap-height 800?)
... and 7 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* trademark (U+2122): from (31.0, 800.0) to (290.0, 800.0) is colinear with segment from (290.0, 800.0) to (294.0, 800.0)
* trademark (U+2122): from (290.0, 800.0) to (294.0, 800.0) is colinear with segment from (294.0, 800.0) to (298.0, 800.0)
* trademark (U+2122): from (294.0, 800.0) to (298.0, 800.0) is colinear with segment from (298.0, 800.0) to (405.0, 800.0) [code: found-colinear-vectors]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? (outline_jaggy_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have jaggy segments:

* longs (U+017F): Quad(QuadBez { p0: (429.0, 560.0), p1: (421.0, 568.0), p2: (418.0, 590.0) })/Quad(QuadBez { p0: (418.0, 590.0), p1: (418.0, 582.0), p2: (414.0, 587.0) }) = 7.765166018425354 degrees
* uni1E9B (U+1E9B): Quad(QuadBez { p0: (429.0, 560.0), p1: (421.0, 568.0), p2: (418.0, 590.0) })/Quad(QuadBez { p0: (418.0, 590.0), p1: (418.0, 582.0), p2: (414.0, 587.0) }) = 7.765166018425354 degrees [code: found-jaggy-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? (outline_semi_vertical)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have semi-vertical/semi-horizontal lines:

* K (U+004B): Line(Line { p0: (276.0, 337.0), p1: (277.0, 46.0) }) (angle: -89.80 degrees, expected: -90.00 degrees)
* uni0136 (U+0136): Line(Line { p0: (276.0, 337.0), p1: (277.0, 46.0) }) (angle: -89.80 degrees, expected: -90.00 degrees)
* M (U+004D): Line(Line { p0: (564.0, 46.0), p1: (563.0, 422.0) }) (angle: 90.15 degrees, expected: 90.00 degrees)
* M (U+004D): Line(Line { p0: (238.0, 422.0), p1: (237.0, 46.0) }) (angle: -90.15 degrees, expected: -90.00 degrees)
* N (U+004E): Line(Line { p0: (439.0, 355.0), p1: (441.0, 754.0) }) (angle: 89.71 degrees, expected: 90.00 degrees)
* N (U+004E): Line(Line { p0: (247.0, 446.0), p1: (246.0, 46.0) }) (angle: -90.14 degrees, expected: -90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (439.0, 355.0), p1: (441.0, 754.0) }) (angle: 89.71 degrees, expected: 90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (247.0, 446.0), p1: (246.0, 46.0) }) (angle: -90.14 degrees, expected: -90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (439.0, 355.0), p1: (441.0, 754.0) }) (angle: 89.71 degrees, expected: 90.00 degrees)
... and 43 others [code: found-semi-vertical]
  
  

</div>
</details>


</div>
</details>


<details><summary>[3] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Medium.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=351,Y=-2 (should be at baseline 0?)
* - Gbreve (U+011E): X=351,Y=-2 (should be at baseline 0?)
* - uni0122 (U+0122): X=351,Y=-2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=351,Y=-2 (should be at baseline 0?)
* - Oslash (U+00D8): X=36,Y=2 (should be at baseline 0?)
* - Uogonek (U+0172): X=412,Y=-1.5 (should be at baseline 0?)
* - g (U+0067): X=351,Y=-2 (should be at baseline 0?)
* - gbreve (U+011F): X=351,Y=-2 (should be at baseline 0?)
* - uni0123 (U+0123): X=351,Y=-2 (should be at baseline 0?)
... and 19 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* Oslash (U+00D8): from (176.0, 563.0) to (176.0, 238.0) is colinear with segment from (176.0, 238.0) to (176.0, 237.0)
* oslash (U+00F8): from (176.0, 563.0) to (176.0, 238.0) is colinear with segment from (176.0, 238.0) to (176.0, 237.0)
* Oslashacute (U+01FE): from (176.0, 563.0) to (176.0, 238.0) is colinear with segment from (176.0, 238.0) to (176.0, 237.0)
* oslashacute (U+01FF): from (176.0, 563.0) to (176.0, 238.0) is colinear with segment from (176.0, 238.0) to (176.0, 237.0) [code: found-colinear-vectors]
  
  

</div>
</details>


</div>
</details>


<details><summary>[2] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-CondensedMedium.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=315.5,Y=-2.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=315.5,Y=-2.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=315.5,Y=-2.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=315.5,Y=-2.5 (should be at baseline 0?)
* - Oslash (U+00D8): X=38,Y=1 (should be at baseline 0?)
* - g (U+0067): X=315.5,Y=-2.5 (should be at baseline 0?)
* - gbreve (U+011F): X=315.5,Y=-2.5 (should be at baseline 0?)
* - uni0123 (U+0123): X=315.5,Y=-2.5 (should be at baseline 0?)
* - gdotaccent (U+0121): X=315.5,Y=-2.5 (should be at baseline 0?)
... and 18 others [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[4] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-Black.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - Ccedilla (U+00C7): X=196,Y=2 (should be at baseline 0?)
* - Ccedilla (U+00C7): X=196,Y=2 (should be at baseline 0?)
* - G (U+0047): X=357.5,Y=2 (should be at baseline 0?)
* - Gbreve (U+011E): X=357.5,Y=2 (should be at baseline 0?)
* - uni0122 (U+0122): X=357.5,Y=2 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=357.5,Y=2 (should be at baseline 0?)
* - Oslash (U+00D8): X=198.5,Y=-2.5 (should be at baseline 0?)
* - ccedilla (U+00E7): X=196,Y=2 (should be at baseline 0?)
* - ccedilla (U+00E7): X=196,Y=2 (should be at baseline 0?)
... and 25 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? (outline_jaggy_segments)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have jaggy segments:

* longs (U+017F): Quad(QuadBez { p0: (381.5, 555.0), p1: (374.0, 563.0), p2: (371.0, 585.0) })/Quad(QuadBez { p0: (371.0, 585.0), p1: (372.0, 569.0), p2: (369.0, 570.5) }) = 4.188831643428055 degrees
* uni1E9B (U+1E9B): Quad(QuadBez { p0: (381.5, 555.0), p1: (374.0, 563.0), p2: (371.0, 585.0) })/Quad(QuadBez { p0: (371.0, 585.0), p1: (372.0, 569.0), p2: (369.0, 570.5) }) = 4.188831643428055 degrees [code: found-jaggy-segments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? (outline_semi_vertical)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have semi-vertical/semi-horizontal lines:

* M (U+004D): Line(Line { p0: (505.0, 46.0), p1: (502.0, 422.0) }) (angle: 90.46 degrees, expected: 90.00 degrees)
* M (U+004D): Line(Line { p0: (241.0, 422.0), p1: (238.0, 46.0) }) (angle: -90.46 degrees, expected: -90.00 degrees)
* N (U+004E): Line(Line { p0: (407.0, 332.0), p1: (410.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* N (U+004E): Line(Line { p0: (234.0, 468.0), p1: (231.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (407.0, 332.0), p1: (410.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* Nacute (U+0143): Line(Line { p0: (234.0, 468.0), p1: (231.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (407.0, 332.0), p1: (410.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
* Ncaron (U+0147): Line(Line { p0: (234.0, 468.0), p1: (231.0, 46.0) }) (angle: -90.41 degrees, expected: -90.00 degrees)
* uni0145 (U+0145): Line(Line { p0: (407.0, 332.0), p1: (410.0, 754.0) }) (angle: 89.59 degrees, expected: 90.00 degrees)
... and 31 others [code: found-semi-vertical]
  
  

</div>
</details>


</div>
</details>


<details><summary>[3] /home/runner/work/blocksync/blocksync/fonts/ttf/Blocksync-ExpandedBold.ttf</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. (contour_count)</summary>
    <div>








- ⚠️ **WARN** This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are
     inferred from the typical amounts of contours observed in a
     large collection of reference font families. The divergences
     listed below may simply indicate a significantly different
     design on some of your glyphs. On the other hand, some of these
     may flag actual bugs in the font such as glyphs mapped to an
     incorrect codepoint. Please consider reviewing the design and
     codepoint assignment of these to make sure they are correct.


    The following glyphs do not have the recommended number of contours:
* currency (U+00A4): found 4, expected one of: [2, 6]
* uni01F5 (U+01F5): found 2, expected one of: [3, 4, 5] [code: contour-count]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Are there any misaligned on-curve points? (outline_alignment_miss)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have on-curve points which have potentially incorrect y coordinates:

* - G (U+0047): X=384.5,Y=-1.5 (should be at baseline 0?)
* - Gbreve (U+011E): X=384.5,Y=-1.5 (should be at baseline 0?)
* - uni0122 (U+0122): X=384.5,Y=-1.5 (should be at baseline 0?)
* - Gdotaccent (U+0120): X=384.5,Y=-1.5 (should be at baseline 0?)
* - Uogonek (U+0172): X=449,Y=2 (should be at baseline 0?)
* - g (U+0067): X=384.5,Y=-1.5 (should be at baseline 0?)
* - gbreve (U+011F): X=384.5,Y=-1.5 (should be at baseline 0?)
* - uni0123 (U+0123): X=384.5,Y=-1.5 (should be at baseline 0?)
* - gdotaccent (U+0121): X=384.5,Y=-1.5 (should be at baseline 0?)
... and 15 others [code: found-misalignments]
  
  

</div>
</details>





<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? (outline_colinear_vectors)</summary>
    <div>








- ⚠️ **WARN** The following glyphs have colinear vectors:

* trademark (U+2122): from (296.0, 800.0) to (302.0, 800.0) is colinear with segment from (302.0, 800.0) to (392.0, 800.0) [code: found-colinear-vectors]
  
  

</div>
</details>


</div>
</details>






### Summary

| ⚠️ WARN | ℹ️ INFO | ✅ PASS | ⏩ SKIP | 
| ---|---|---|---|
| 80 | 130 | 1920 | 1181 | 
| 2% | 4% | 58% | 36% | 



