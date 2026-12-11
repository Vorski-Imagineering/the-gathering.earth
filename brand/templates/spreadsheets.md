# Spreadsheets in The Gathering brand

## Quickest: start from the template

Open [the spreadsheet template](<The Gathering - spreadsheet template.xlsx>) in Google Sheets (upload it to Drive first), then **File → Save as Google Sheets**. It has the title, header row, striped rows, total row and status colours already set. Then set the theme below, so charts match too.

## Set the theme (Google Sheets, once per file)

**Format → Theme → Customize**, then:

| Setting | Value |
|---|---|
| Font | Red Hat Text (if the list doesn't offer it, see "Fonts" below) |
| Text | `#192F2B` |
| Chart background | `#FFFFFF` |
| Accent 1 | `#192F2B` forest |
| Accent 2 | `#989B4B` olive |
| Accent 3 | `#347A9D` turquoise |
| Accent 4 | `#D4A36B` clay |
| Accent 5 | `#853B1D` earth red |
| Accent 6 | `#A8DACA` soft turquoise |
| Link | `#2C6784` |

Charts take the accents in this order. Once one file has the theme, try **Import theme** at the bottom of the same sidebar in the next file.

## A colour for each tab

Give each tab one row of this palette: the tab's own colour, its header row and its stripes. Fonts, status colours and chart accents stay the same on every tab.

| Name | Tab and header | Header text | Stripe |
|---|---|---|---|
| Forest | `#192F2B` | `#F6F7EE` | `#F6F7EE` |
| Olive | `#989B4B` | `#192F2B` | `#F0F1E1` |
| Turquoise | `#2C6784` | `#F6F7EE` | `#E6F0F3` |
| Deep teal | `#386B62` | `#F6F7EE` | `#E8F2F0` |
| Clay | `#D4A36B` | `#192F2B` | `#F8EFE5` |
| Earth red | `#853B1D` | `#F6F7EE` | `#F5E9E4` |
| Beige | `#EAE1CA` | `#192F2B` | `#F7F3E9` |
| Soft turquoise | `#A8DACA` | `#192F2B` | `#E9F5F1` |

- **Apply it:** right-click the tab, **Change colour**; then the header fill and text; then **Format → Alternating colors → Custom** with colour 1 `#FFFFFF` and colour 2 the stripe.
- Forest is for the summary or first tab. Use the others in the order above, and keep a tab's colour once people know it.
- Past eight tabs, repeat a colour for tabs that belong together.
- The country colours are left out: they are for the location logos. No orange.

## Format an existing sheet

1. **Fonts:** select everything (Cmd+A) and set Red Hat Text, 10, colour `#192F2B`. Add the fonts through the font menu's **More fonts**.
2. **Header row:** fill `#192F2B`, text `#F6F7EE`, Red Hat Display bold. **View → Freeze → 1 row**.
3. **Stripes:** select the table, **Format → Alternating colors → Custom**: header `#192F2B`, colour 1 `#FFFFFF`, colour 2 `#F6F7EE`, footer `#E7E8CF`.
4. **Title** (if there is one above the table): Newsreader, 22.
5. **Gridlines:** **View → Show → Gridlines** off for sheets people read; leave them on for working data.
6. **Status colours:** **Format → Conditional formatting → Text is exactly**:

| Word | Fill | Text |
|---|---|---|
| Done | `#D0E6E2` | `#192F2B` |
| Waiting | `#EAE1CA` | `#853B1D` |
| Overdue | `#FBE0DC` | `#B42318` |

## Rules

- No orange. It is for ticket and join-list buttons only.
- Always write the status word; colour alone doesn't carry it.
- Don't put small olive text on white, or white text on olive.
- Restyling a sheet that others or a script use (such as the books): change colours and fonts only. Don't insert title rows or move columns.
