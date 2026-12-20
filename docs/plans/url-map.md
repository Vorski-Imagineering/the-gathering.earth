# URL map: the Canva addresses and where each one goes

Written by `python3 scripts/url-map.py` (do not edit by hand). Canva sitemap read on 2026-12-20: 33 addresses. Inventory: 63 known Canva paths in all ([inventory](../../Documents/website-migration/inventory.csv)).

Of the 33 sitemap addresses: **3 built** (Astro), **15 archive** (frozen copy at the same address), **0 forwarded**, **15 gaps** (no page in this repository yet).

Kinds: **built** = an Astro page at the same path; **archive** = the frozen Canva copy, same path; **forwarded** = a redirect page to the archive page; **GAP** = nothing here yet, so after the domain moves this address would return 404 until the page is rebuilt (or a forward is added). Canva's addresses have no trailing slash; GitHub Pages redirects `/dna` to `/dna/`.

## The 33 addresses of the live Canva sitemap

| Canva address | Kind | New address | Canva status | Proposed treatment |
|---|---|---|---|---|
| `/podcasts` | GAP |  | active | rewrite |
| `/2024-participants-guide` | archive | `/2024-participants-guide/` | historical | archive as-is |
| `/2024-partnership-invitation` | archive | `/2024-partnership-invitation/` | historical | archive as-is |
| `/2024-portugal` | archive | `/2024-portugal/` | historical | archive as-is |
| `/2024-portugal-camp-build` | archive | `/2024-portugal-camp-build/` | historical | archive as-is |
| `/2024-portugal-choose-camp` | archive | `/2024-portugal-choose-camp/` | historical | archive as-is |
| `/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal` | archive | `/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | archive as-is |
| `/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal` | archive | `/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | archive as-is |
| `/2024-top` | archive | `/2024-top/` | historical | archive as-is |
| `/coherence-mvp` | archive | `/coherence-mvp/` | historical | archive as-is |
| `/connect-for-action` | archive | `/connect-for-action/` | historical | archive as-is |
| `/guatemala-esp` | archive | `/guatemala-esp/` | historical | archive as-is |
| `/czechia-2025-choose-camp` | archive | `/czechia-2025-choose-camp/` | historical | archive as-is |
| `/czechia2025-coherence-studio` | archive | `/czechia2025-coherence-studio/` | historical | archive as-is |
| `/guatemala` | archive | `/guatemala/` | historical | archive as-is |
| `/archived-top-page` | archive | `/archived-top-page/` | historical | archive as-is |
| `/nft` | GAP |  | decide | archive? |
| `/invitacion-camp-leaders` | GAP |  | decide | archive? |
| `/czechia` | GAP |  | active | rewrite |
| `/brand` | GAP |  | active | rewrite |
| `/portugal-camp-landing` | GAP |  | decide | rewrite? |
| `/tgp26-crowdfunding` | GAP |  | decide | archive? |
| `/partnership-camp-invitation-template` | GAP |  | decide | drop? |
| `/portugal` | GAP |  | active | rewrite |
| `/portugal-pt` | GAP |  | active | rewrite |
| `/` | built | `/` | active | rewrite |
| `/dna` | built | `/dna/` | active | rewrite |
| `/host-invite` | GAP |  | active | rewrite |
| `/partner` | GAP |  | active | rewrite |
| `/sitemap` | built | `/sitemap/` | active | rewrite |
| `/mexico` | GAP |  | decide | archive? |
| `/mexico-esp` | GAP |  | decide | archive? |
| `/que-es-the-gathering-mx` | GAP |  | decide | archive? |

## The other Canva pages (live, but not in the sitemap)

| Canva address | Kind | New address | Canva status | Proposed treatment |
|---|---|---|---|---|
| `/about-the-gathering-mx-eng-live` | GAP |  | decide | archive? |
| `/brand-agency-portfolio-website-in-white-black-sleek-monochrome-style` | GAP |  | decide | drop? |
| `/collaborator-webpage-portugal` | GAP |  | decide | rewrite? |
| `/czechia-pop-up` | GAP |  | decide | archive? |
| `/glamping-guide` | GAP |  | decide | rewrite? |
| `/mexico-2026-crowdfunding` | GAP |  | decide | archive? |
| `/mexico-media-kit` | GAP |  | decide | archive? |
| `/mexico-website-v3-esp-draft` | GAP |  | decide | drop? |
| `/mx-2026-artizen` | GAP |  | decide | archive? |
| `/pt-partnership-camp-invitation-the-gathering-portugal-2027` | GAP |  | decide | rewrite? |
| `/summit` | GAP |  | decide | archive? or move to coherence.tv |
| `/tgp26-role-artist-and-media-hub-lead` | GAP |  | decide | archive? or rewrite |
| `/tgp26-role-camps-lead` | GAP |  | decide | archive? or rewrite |
| `/tgp26-role-production-lead` | GAP |  | decide | archive? or rewrite |
| `/tgp26-role-volunteer-coordinator-and-collaborator-weaver` | GAP |  | decide | archive? or rewrite |
| `/tgp27-collaborator-roles` | GAP |  | decide | rewrite? |
| `/choose-camp` | forwarded | `/2024-portugal-choose-camp/` | historical | restore from Wayback? |
| `/es` | forwarded | `/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | restore from Wayback? |
| `/eternalforest` | forwarded | `/2024-portugal-choose-camp/` | historical | restore from Wayback? |
| `/fifth-fire-pilgrimage-2025` | archive | `/fifth-fire-pilgrimage-2025/` | historical | archive as-is |
| `/gatherers-guide` | forwarded | `/2024-participants-guide/` | historical | restore from Wayback? |
| `/grandmother-circle-san-marcos` | archive | `/grandmother-circle-san-marcos/` | historical | archive as-is |
| `/live-the-gathering-website-rebrand-2025` | archive | `/live-the-gathering-website-rebrand-2025/` | historical | archive as-is |
| `/project-guide-coherence-2025-mvp` | archive | `/project-guide-coherence-2025-mvp/` | historical | archive as-is |
| `/pt` | forwarded | `/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | restore from Wayback? |
| `/regenaissancecamp` | forwarded | `/2024-portugal-choose-camp/` | historical | restore from Wayback? |
| `/website-coherence-2025-mvp-website` | archive | `/website-coherence-2025-mvp-website/` | historical | archive as-is |
| `/partner-invitation` | GAP |  | broken link | fix the link |
| `/portugal-tickets` | GAP |  | broken link | fix the link |
| `/tgp26-collaborator-roles` | GAP |  | broken link | redirect to /tgp27-collaborator-roles |

## Gaps by what the inventory says to do

- **active / rewrite**: `/podcasts`, `/czechia`, `/brand`, `/portugal`, `/portugal-pt`, `/host-invite`, `/partner`
- **broken link / fix the link**: `/partner-invitation`, `/portugal-tickets`
- **broken link / redirect to /tgp27-collaborator-roles**: `/tgp26-collaborator-roles`
- **decide / archive?**: `/nft`, `/invitacion-camp-leaders`, `/tgp26-crowdfunding`, `/mexico`, `/mexico-esp`, `/que-es-the-gathering-mx`, `/about-the-gathering-mx-eng-live`, `/czechia-pop-up`, `/mexico-2026-crowdfunding`, `/mexico-media-kit`, `/mx-2026-artizen`
- **decide / archive? or move to coherence.tv**: `/summit`
- **decide / archive? or rewrite**: `/tgp26-role-artist-and-media-hub-lead`, `/tgp26-role-camps-lead`, `/tgp26-role-production-lead`, `/tgp26-role-volunteer-coordinator-and-collaborator-weaver`
- **decide / drop?**: `/partnership-camp-invitation-template`, `/brand-agency-portfolio-website-in-white-black-sleek-monochrome-style`, `/mexico-website-v3-esp-draft`
- **decide / rewrite?**: `/portugal-camp-landing`, `/collaborator-webpage-portugal`, `/glamping-guide`, `/pt-partnership-camp-invitation-the-gathering-portugal-2027`, `/tgp27-collaborator-roles`
