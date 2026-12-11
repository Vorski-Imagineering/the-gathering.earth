# Image frames

The wavy frames that photos sit in on our Canva pages, rebuilt for the new site in plain CSS.

`tg-frames.svg` holds the two shapes, traced exactly from Canva's mask designs "Mask 1" (the top
edge dips in the middle) and "Mask 2" (it peaks). They are clip paths in `objectBoundingBox`
units, so one shape fits a photo of any size and stays sharp. Include the SVG once per page, then:

```html
<figure class="tg-frame"><img src="photo.jpg" alt="…"></figure>          <!-- frame 1 -->
<figure class="tg-frame wave-2"><img src="photo.jpg" alt="…"></figure>   <!-- frame 2 -->
<figure class="tg-frame shade"><img …><figcaption>…</figcaption></figure> <!-- forest gradient + title -->
<figure class="tg-frame"><img …><img class="squiggle" src="squiggle.png" alt=""></figure>
```

```css
.tg-frame { position: relative; aspect-ratio: 1440 / 1039.5; margin: 0; }
.tg-frame > img { width: 100%; height: 100%; object-fit: cover; display: block; clip-path: url(#tg-frame-1); }
.tg-frame.wave-2 > img, .tg-frame.wave-2::after { clip-path: url(#tg-frame-2); }
.tg-frame.shade::after { content: ""; position: absolute; inset: 0; clip-path: url(#tg-frame-1);
  background: linear-gradient(90deg, rgba(25,47,43,.95), rgba(25,47,43,.6) 40%, rgba(25,47,43,0) 85%); }
.tg-frame .squiggle { position: absolute; left: -3%; width: 106%; bottom: -18%; pointer-events: none; z-index: 2; }
```

The working demo, with our photos, is in the LDA Drive at `Website/Canva images/frames/demo/`,
beside the Canva originals (the mask PDFs and PNGs). The squiggles need a clean transparent
cut-out before they go on the site: the demo's is a quick colour-key and leaves a pale fringe.
