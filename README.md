# PocketNoteBook
A script to convert the mess of PocketBook notes HTML exports into usable Markdown files.

## Current features
- extract title, author, highlighted snippets and comment
- attempt concatenation of short snippets into sentences
- format text one sentence per line (with punctuation- and language-agnostic segmentation via [wtpsplit](https://github.com/segment-any-text/wtpsplit))
- ignore linebreaks from PDFs
- maintain relationship between highlighted text and comments (the highlighted snippet is marked in bold and the comment attached to it follows it, enclosed in square brackets)

## Example
The following export fragment

```html
<div id="1F2468FA-FB4C-5CE3-BDFD-B92062630235" class="bookmark bm-color-cian">
      <p class="bm-page">43</p>
      <div class="bm-text">
        <p>Fontich och Camps (2014) konstaterar däremot att eftersom <br/>elever har en viss implicit kunskap  om språk, eller epilingvistisk förståelse  som <br/>Gombert (1992) uttrycker det,</p>
      </div>
    </div>
    <div id="230D2714-DE34-51A5-AF6E-42F4C4ED2087" class="bookmark bm-color-cian">
      <p class="bm-page">43</p>
      <div class="bm-text">
        <p>kan</p>
      </div>
    </div>
    <div id="243AE62C-0C11-543A-AB1E-B5025E288BC2" class="bookmark bm-color-cian">
      <p class="bm-page">43</p>
      <div class="bm-text">
        <p>vara</p>
      </div>
    </div>
    <div id="1C0ED1AC-E2B8-50DC-BE9E-7D0D06B57A31" class="bookmark bm-color-cian">
      <p class="bm-page">43</p>
      <div class="bm-text">
        <p>från implicit till <br/>explicit och tvärtom.</p>
      </div>
      <div class="bm-note">
        <p>ännu mer inom andraspråksinlärning!</p>
      </div>
    </div>
```

which the browser renders as

![example (rendered)](example.png)

is converted to

> Fontich och Camps (2014) konstaterar däremot att eftersom elever har en viss implicit kunskap  om språk, eller epilingvistisk förståelse  som Gombert (1992) uttrycker det, kan vara **från implicit till explicit och tvärtom.** [ännu mer inom andraspråksinlärning!] 

## Planned features
- deal with hyphenation
- add missing spaces due to linebreaks in the PDF
- attempt to reorder sentences (they may go out of order when highlights come from a PDF multiple columns in the same page)