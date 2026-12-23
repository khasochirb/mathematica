# Topic packs (printed PDFs, one folder per topic)

`G8-ALG-04` («Шугаман тэгшитгэл») is the sample. Khas corrects it first; the
corrected version becomes the template for other topics. Nothing here is served
by the site, and the Mongolian is not yet approved.

```
python3 scripts/topic-pack/g8_alg_04.py       # checks every answer, writes source.json
node scripts/topic-pack/render.js G8-ALG-04   # draws all seven PDFs (or name some: … Quiz)
```

- Edit the builder, never `source.json` or a PDF. The Problem Bank PDFs read
  `data/problembank-mn/8.json`, so they always match the site.
- Codes: grade, strand, then the topic's place in the site's course order.
  `.1` to `.6` are the skills. They are printed labels; records use the
  site's skill id `bank.8.linear-equations`.
- File names: `MP_<code>_<document>_v<n>.pdf`. A new version adds a line below.

## Changes

- **G8-ALG-04 v1** (23 Dec 2026): first sample. Topic Sheet, Practice Set,
  Quiz, Problem Bank, and worked solutions for the last three.
- **G8-ALG-04 v2** (23 Dec 2026): Khas's corrections. «Үгэн бодлого» is now
  «Өгүүлбэртэй бодлого» and the difficulty stars are gone.
