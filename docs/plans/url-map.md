# URL map: the Canva addresses and where each one goes

Written by `python3 scripts/url-map.py` (do not edit by hand). Canva sitemap read on 2026-12-20: 33 addresses. Inventory: 63 known Canva paths in all ([inventory](../../Documents/website-migration/inventory.csv)).

Of the 33 sitemap addresses: **8 built** (Astro), **15 archive** (frozen copy at the same address), **9 forwarded**, **1 held back** (built, not committed; reason in the last column), **0 gaps** (no page, nothing built).

Kinds: **built** = an Astro page at the same path; **archive** = the frozen Canva copy, same path; **forwarded** = a redirect page to the address shown; **held** = the page is rebuilt (docs/held/, git-ignored) but not in the build, for the reason given; **GAP** = nothing here yet, so after the domain moves this address would return 404 until the page is rebuilt (or a forward is added). Canva's addresses have no trailing slash; GitHub Pages redirects `/dna` to `/dna/`.

## The 33 addresses of the live Canva sitemap

| Canva address | Kind | New address | Canva status | Proposed treatment | Why held |
|---|---|---|---|---|---|
| `/podcasts` | built | `/podcasts/` | active | rewrite |  |
| `/2024-participants-guide` | archive | `/2024-participants-guide/` | historical | archive as-is |  |
| `/2024-partnership-invitation` | archive | `/2024-partnership-invitation/` | historical | archive as-is |  |
| `/2024-portugal` | archive | `/2024-portugal/` | historical | archive as-is |  |
| `/2024-portugal-camp-build` | archive | `/2024-portugal-camp-build/` | historical | archive as-is |  |
| `/2024-portugal-choose-camp` | archive | `/2024-portugal-choose-camp/` | historical | archive as-is |  |
| `/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal` | archive | `/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | archive as-is |  |
| `/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal` | archive | `/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | archive as-is |  |
| `/2024-top` | archive | `/2024-top/` | historical | archive as-is |  |
| `/coherence-mvp` | archive | `/coherence-mvp/` | historical | archive as-is |  |
| `/connect-for-action` | archive | `/connect-for-action/` | historical | archive as-is |  |
| `/guatemala-esp` | archive | `/guatemala-esp/` | historical | archive as-is |  |
| `/czechia-2025-choose-camp` | archive | `/czechia-2025-choose-camp/` | historical | archive as-is |  |
| `/czechia2025-coherence-studio` | archive | `/czechia2025-coherence-studio/` | historical | archive as-is |  |
| `/guatemala` | archive | `/guatemala/` | historical | archive as-is |  |
| `/archived-top-page` | archive | `/archived-top-page/` | historical | archive as-is |  |
| `/nft` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/invitacion-camp-leaders` | forwarded | `/` | decide | archive? |  |
| `/czechia` | built | `/czechia/` | active | rewrite |  |
| `/brand` | built | `/brand/` | active | rewrite |  |
| `/portugal-camp-landing` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/tgp26-crowdfunding` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |
| `/partnership-camp-invitation-template` | held |  | decide | drop? | a template (the inventory: probably should not be public) |
| `/portugal` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/portugal-pt` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/` | built | `/` | active | rewrite |  |
| `/dna` | built | `/dna/` | active | rewrite |  |
| `/host-invite` | built | `/host-invite/` | active | rewrite |  |
| `/partner` | built | `/partner/` | active | rewrite |  |
| `/sitemap` | built | `/sitemap/` | active | rewrite |  |
| `/mexico` | forwarded | `/` | decide | archive? |  |
| `/mexico-esp` | forwarded | `/` | decide | archive? |  |
| `/que-es-the-gathering-mx` | forwarded | `/` | decide | archive? |  |

## The other Canva pages (live, but not in the sitemap)

| Canva address | Kind | New address | Canva status | Proposed treatment | Why held |
|---|---|---|---|---|---|
| `/about-the-gathering-mx-eng-live` | forwarded | `/` | decide | archive? |  |
| `/brand-agency-portfolio-website-in-white-black-sleek-monochrome-style` | GAP |  | decide | drop? |  |
| `/collaborator-webpage-portugal` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/czechia-pop-up` | forwarded | `/czechia/` | decide | archive? |  |
| `/glamping-guide` | archive | `/glamping-guide/` | historical | archive as-is |  |
| `/mexico-2026-crowdfunding` | forwarded | `/` | decide | archive? |  |
| `/mexico-media-kit` | forwarded | `/` | decide | archive? |  |
| `/mexico-website-v3-esp-draft` | GAP |  | decide | drop? |  |
| `/mx-2026-artizen` | forwarded | `/` | decide | archive? |  |
| `/pt-partnership-camp-invitation-the-gathering-portugal-2027` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/summit` | forwarded | `https://coherence.tv/` | decide | archive? or move to coherence.tv |  |
| `/tgp26-role-artist-and-media-hub-lead` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |
| `/tgp26-role-camps-lead` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |
| `/tgp26-role-production-lead` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |
| `/tgp26-role-volunteer-coordinator-and-collaborator-weaver` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |
| `/tgp27-collaborator-roles` | forwarded | `https://gatheringoftribes.world/` | retired | kept unpublished in archive/, forwards to gatheringoftribes.world |  |
| `/choose-camp` | forwarded | `/2024-portugal-choose-camp/` | historical | restore from Wayback? |  |
| `/es` | forwarded | `/2024-portugal-es-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | restore from Wayback? |  |
| `/eternalforest` | forwarded | `/2024-portugal-choose-camp/` | historical | restore from Wayback? |  |
| `/fifth-fire-pilgrimage-2025` | archive | `/fifth-fire-pilgrimage-2025/` | historical | archive as-is |  |
| `/gatherers-guide` | forwarded | `/2024-participants-guide/` | historical | restore from Wayback? |  |
| `/grandmother-circle-san-marcos` | archive | `/grandmother-circle-san-marcos/` | historical | archive as-is |  |
| `/live-the-gathering-website-rebrand-2025` | archive | `/live-the-gathering-website-rebrand-2025/` | historical | archive as-is |  |
| `/project-guide-coherence-2025-mvp` | archive | `/project-guide-coherence-2025-mvp/` | historical | archive as-is |  |
| `/pt` | forwarded | `/2024-portugal-pt-gathering-of-tribes-2024-11-15-september-2024-portugal/` | historical | restore from Wayback? |  |
| `/regenaissancecamp` | forwarded | `/2024-portugal-choose-camp/` | historical | restore from Wayback? |  |
| `/website-coherence-2025-mvp-website` | archive | `/website-coherence-2025-mvp-website/` | historical | archive as-is |  |
| `/partner-invitation` | forwarded | `/partner/` | broken link | fix the link |  |
| `/portugal-tickets` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |
| `/tgp26-collaborator-roles` | forwarded | `https://gatheringoftribes.world/` | retired | forwards to gatheringoftribes.world |  |

## Gaps by what the inventory says to do

- **decide / drop?**: `/brand-agency-portfolio-website-in-white-black-sleek-monochrome-style`, `/mexico-website-v3-esp-draft`
