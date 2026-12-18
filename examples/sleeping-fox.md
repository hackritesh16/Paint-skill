# Luna ke saath practice · Soyi hui lomdi

> “Ek narangi lomdi banao jo gol hokar apni cream tip wali poonch par so rahi ho. Shaam ka sukoon dikhe.”

**Pose pehle samjho.** Peeth ek bada ubhaar hai, sir baayen hai aur poonch saamne takiya banati hai. Band aankhein aur poonch ko chhooti naak se neend ka ehsaas aayega. Ye original illustration hai. Reference aur code ki zaroorat nahi hai.

Naya **1000 × 800 px** canvas lo. Saare points canvas ke upar-baayen kone se hain. Ellipse ke liye pehla point box ka upper-left aur doosra lower-right hai. Shapes mein **No outline** aur **Solid color** chuno. Pehli ellipse par verify karo ki fill kis swatch se aa raha hai. Har shape commit karo, phir agli banao.

| Pass | Color | Paint mein kya karna hai |
|---|---|---|
| Shaam | `#24454A` | Khaali canvas ko Fill se bharo. |
| Zameen par saaya | `#152F35` | Patli ellipse `(152,574)–(880,686)` banao. |
| Peeth | `#C4522B` | Ellipse `(278,170)–(838,616)` banao. |
| Kaan | Wahi rang | Polygon se baaya kaan `(186,356) → (166,169) → (312,287)` aur daaya `(354,288) → (482,155) → (487,356)` banao. Dono alag triangles band karo. |
| Chehra | `#F38438` | Ellipse `(150,250)–(520,557)` se kaanon ki jad dhako. |

**Fit view mein dekho.** Dono kaanon ki nok aur peeth ka gol ubhaar dikhna chahiye. Abhi pose theek karna aasaan hai.

1. **Gaal aur poonch.** `#FFE6BC` se dono gaal `(174,369)–(346,528)` aur `(326,369)–(496,528)` banao. Isi rang ki lambi ellipse `(204,462)–(864,656)` saamne rakho. Ek hi tool aur rang se teeno shapes ho gayi.
2. **Poonch ki tip.** Upar `#F38438` ki ellipse `(358,453)–(866,665)` rakho. Baayen bacha cream hissa tip hai. Zoom karke dekho ki doosri taraf cream ki patli lakeer galti se na bach gayi ho.
3. **Band aankhein.** `#38252A` ke 6 px Brush se `(240,390) → (253,399) → (267,402) → (281,399) → (294,390)` ko ek halki golai wale stroke mein jodo. Mouse uthao. Doosri aankh ke liye har x mein 135 jodo. Dono aankhon ke beech line nahi honi chahiye.
4. **Naak.** Isi dark rang ka chhota solid Polygon `(320,450) → (354,450) → (337,476)` banao. Fit view mein agar naak aur poonch ke beech gap lage to sirf naak ki nok thodi neeche badhao.

**Painting wala texture maanga ho** to upar-baayen se roshni socho. Peeth ke upar kuch chhote `#F38438` Oil strokes uski golai mein lagao. Poonch ke neeche `#C4522B` ki tooti hui chhaaya rakho. Chehre ko shaant rehne do. Fit view mein aankhein aur naak sabse pehle dikhni chahiye.

**Optional helpers.** For the eyes alone, [fox-eyes.json](fox-eyes.json) contains the two separate paths. If scripts are allowed, validate the plan with `python scripts/paint.py validate examples/fox-eyes.json`. Follow the [runner setup](../README.md#optional-windows-runner), select the dark Brush and use `python scripts/paint.py draw examples/fox-eyes.json` once in place of the two hand strokes. Inspect before adding the nose.
