---
name: card-studio
description: Use when making Instagram, Telegram or LinkedIn post cards (1080x1350) or Stories (1080x1920) in one consistent style without Figma: a headline over a photo with a native-looking Notes, chat, calendar or to-do window, a big number, or a numbered list.
---

# Card studio

Cards look like one brand when they come from one brand file and a few layouts. You write a short JSON file; `tools/card-studio/card_studio.py` renders every card with headless Chrome.

## Before you start

- A `brand.json`: name, handle, colours, font, mark. Copy `examples/tidepool/cards/brand.json` and change it.
- Photos the owner took or has the rights to. Never a stranger's photo, a screenshot of someone's post, or a face the person hasn't agreed to show.
- Chrome or Chromium. Python 3.9 or later. Pillow is optional (it adds a JPG next to each PNG).

## Pick the layout

| Layout | When | Fields |
| --- | --- | --- |
| `photo` | The default for a feed: a real photo, a big headline, one window with the fact or the prompt | `photo`, `headline`, `window`, optional `head`, `size`, `focus`, `wx`, `wy` |
| `number` | The post is about one strong number | `headline`, `grey`, `number`, `takeaway` |
| `list` | A checklist or a digest of 3 to 5 lines | `headline`, `grey`, `items` |

Add `"format": "story"` for 1080x1920. Window types: `notes`, `chat`, `calendar`, `todo` (fields in the script's header).

Don't use `number` just because a digit can be found in the post. A feed of big numbers looks the same every day; rotate layouts.

## Steps

1. Write one card per post in `cards.json`. Headline under about 45 characters, one idea per card.
2. Copy window text exactly from the source (a real prompt, a real forecast). Never invent a quote or a result to fill a window.
3. Render: `python3 tools/card-studio/card_studio.py brand.json cards.json out/`
4. Look at every image at phone size. Check that nothing is cut, the headline doesn't sit on a face, and the window doesn't cover the subject. Move it with `wx`, `wy` or `head: "bottom"`.
5. Show the owner the images. They post them.

## Never

- Post or schedule anything.
- Put a number on a card that the owner can't point to a source for.
- Use a font without a licence that allows it. Open fonts (OFL) are fine; say which in the brand file.

## Self-check

- Every card rendered without an error, at the right size.
- No two cards in a row use the same layout.
- Every window's text can be traced to its source.
