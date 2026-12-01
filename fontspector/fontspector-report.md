## FontSpector report

fontspector version: 1.9.0






## Check results




<details><summary>[2] fonts/variable/Blocksync[wdth,wght].ttf</summary>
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
* - gdotaccent (U+0121): X=352.5,Y=-2 (should be at baseline 0?)
* - q (U+0071): X=366.5,Y=1 (should be at baseline 0?)
* - uogonek (U+0173): X=412,Y=-1.5 (should be at baseline 0?)
* - Gcaron (U+01E6): X=352.5,Y=-2 (should be at baseline 0?)
* - Gstroke (U+01E4): X=352.5,Y=-2 (should be at baseline 0?)
* - gcaron (U+01E7): X=352.5,Y=-2 (should be at baseline 0?)
* - gstroke (U+01E5): X=352.5,Y=-2 (should be at baseline 0?)
* - uni01F4 (U+01F4): X=352.5,Y=-2 (should be at baseline 0?)
* - uni01F5 (U+01F5): X=352.5,Y=-2 (should be at baseline 0?)
* - uni1E20 (U+1E20): X=352.5,Y=-2 (should be at baseline 0?)
* - uni1E21 (U+1E21): X=352.5,Y=-2 (should be at baseline 0?)
* - uni1EA8 (U+1EA8): X=332,Y=1067 (should be at ascender 1069?)
* - uni1EA9 (U+1EA9): X=332,Y=1067 (should be at ascender 1069?)
* - uni1EC2 (U+1EC2): X=253,Y=1067 (should be at ascender 1069?)
* - uni1EC3 (U+1EC3): X=253,Y=1067 (should be at ascender 1069?)
* - uni1ED4 (U+1ED4): X=335,Y=1067 (should be at ascender 1069?)
* - uni1ED5 (U+1ED5): X=335,Y=1067 (should be at ascender 1069?) [code: found-misalignments]
  
  

</div>
</details>


</div>
</details>


<details><summary>[1] fonts/variable</summary>
<div>


<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. (googlefonts/metadata/unreachable_subsetting)</summary>
    <div>








- ⚠️ **WARN** fonts/variable/Blocksync[wdth,wght].ttf: The following codepoints supported by the font are not covered by any subsets defined in the font's metadata file, and will never be served. You can solve this by either manually adding additional subset declarations to METADATA.pb, or by editing the glyphset definitions.

* U+02D8 BREVE: try adding one of: yi, canadian-aboriginal
* U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi
* U+02DB OGONEK: try adding one of: canadian-aboriginal, yi
* U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: tifinagh, cherokee, coptic, math
* U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh
* U+0307 COMBINING DOT ABOVE: try adding one of: tai-le, old-permic, syriac, malayalam, duployan, canadian-aboriginal, math, coptic, hebrew, todhri, tifinagh
* U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan
* U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee
* U+030C COMBINING CARON: try adding one of: cherokee, tai-le
* U+0312 COMBINING TURNED COMMA ABOVE: try adding math
* U+0315 COMBINING COMMA ABOVE RIGHT: try adding math
* U+0326 COMBINING COMMA BELOW: try adding math
* U+0327 COMBINING CEDILLA: try adding math
* U+0331 COMBINING MACRON BELOW: try adding one of: sunuwar, thai, caucasian-albanian, tifinagh, cherokee, syriac, gothic
* U+25CC DOTTED CIRCLE: try adding one of: oriya, telugu, kharoshthi, hanunoo, mandaic, tai-viet, tirhuta, warang-citi, bassa-vah, tai-le, saurashtra, gujarati, javanese, music, mahajani, tagalog, kannada, brahmi, rejang, soyombo, math, thaana, grantha, tifinagh, zanabazar-square, pahawh-hmong, bengali, balinese, symbols, hebrew, phags-pa, duployan, thai, myanmar, coptic, new-tai-lue, limbu, mende-kikakui, modi, chakma, mongolian, osage, siddham, takri, sharada, tai-tham, marchen, cham, tibetan, devanagari, wancho, canadian-aboriginal, old-permic, buhid, gunjala-gondi, khmer, meetei-mayek, nko, sogdian, khojki, sundanese, miao, tamil, adlam, sinhala, caucasian-albanian, batak, syloti-nagri, hanifi-rohingya, kaithi, malayalam, tagbanwa, dogra, bhaiksuki, ahom, psalter-pahlavi, armenian, lao, khudawadi, masaram-gondi, yi, buginese, syriac, newa, lepcha, manichaean, kayah-li, gurmukhi, elbasan

Or you can add the above codepoints to one of the subsets supported by the font: latin-ext, latin, vietnamese [code: unreachable-subsetting]
  
  

</div>
</details>


</div>
</details>






### Summary

| ⚠️ WARN | ℹ️ INFO | ✅ PASS | ⏩ SKIP | 
| ---|---|---|---|
| 3 | 8 | 131 | 60 | 
| 1% | 4% | 65% | 30% | 



