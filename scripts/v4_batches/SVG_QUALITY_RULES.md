# TradeSync PG — Global SVG Quality & Shape Rules (v4.3+)

These rules are **mandatory** for every Pokémon, regional/alternate form, costume, Mega Evolution, Gigantamax, and special battle form SVG generated in `assets/v4-sprites/`. Any SVG that fails the automated gate (`scripts/audit_v4_sprites.py`) or visual contact-sheet inspection MUST be rebuilt before shipping.

---

## 1. Visual Style & Linework Hierarchy
- **Canvas:** `viewBox="0 0 512 512"`, creature centered around `(256, 260)` filling **70%–84%** of the canvas width/height so cards look visually balanced at both 48 px thumbnails and 512 px previews.
- **Art Style:** Unified cel-shaded stylized anime-chibi vector art (matching the clarity of Poliwag `#060` / Poliwhirl `#061` / Charmander `#004` elevated with clean cel-shading, specular highlights, and anatomical silhouette accuracy).
- **Stroke Hierarchy (`OUTLINE = "#0f172a"`):**
  - Primary body/head/limb silhouette: `stroke="#0f172a" stroke-width="8"` (or `9` for heavy/armored creatures), `stroke-linejoin="round" stroke-linecap="round"`.
  - Secondary internal anatomy (belly plates, collar, ears, paws, beak, fins): `stroke-width="5"` to `"7"`.
  - Fine markings, stripes, fur/feather lines, claws, facial contours: `stroke-width="3"` to `"5"`.
  - Cel-shading shadows (`#000000` opacity `0.16–0.22`) and specular highlights (`#ffffff` opacity `0.24–0.38`): **stroke-free**.

## 2. Silhouette & Anatomical Fidelity (Zero Generic Blobs)
- **Every species must be recognizable from its black silhouette alone.**
- **Forbidden shortcuts:**
  - NO generic "bowling-pin", "snowman", "pill/jellybean", "toaster", "hourglass", "traffic cone", or "3 concentric circles" bodies.
  - NO copy-pasting the same body silhouette across distinct species (even evolutionary lines or trios like Okidogi/Munkidori/Fezandipiti, Tornadus/Thundurus/Landorus, or Kanto/Alola/Galar/Paldea forms must have distinct anatomy & posture).
- **Minimum Structural Complexity:**
  - Standard creatures: **>= 12 anatomical SVG primitives** (with **>= 4** curved `<path>` or custom `<polygon>` silhouettes, never just 3–5 circles/rects).
  - Genuinely geometric/minimalist species (e.g. Voltorb, Electrode, Ditto, Unown, Solosis, Meltan): **>= 10 layered primitives** including inner cel-shading, highlight, expressive face/eyes, and signature detail.
- **Required Anatomical Checklist (as applicable to the species):**
  1. Distinct head shape + snout/muzzle/beak/jaw/mandibles.
  2. Signature appendages: ears, horns, crests, antennae, fins, wings, spines, vines, mane, shell, armor plates.
  3. Expressive limbs/paws/claws/flippers/feet positioned naturally (never floating detached ovals).
  4. Tail (curled, spiked, flamed, feathered, ringed, etc.) drawn behind or wrapping cleanly around the body.
  5. Expressive species-accurate eyes (white sclera or colored iris + dark pupil + crisp white specular catchlight — or authentic closed/slit/visor/compound eyes where canonical).
  6. Cel-shading shadow arc + top-left highlight sheen on main body/head.

## 3. Authentic Normal & Shiny Color Rules
- **Minimum 3–4 authentic species colors** visibly rendered (`c1` primary body, `c2` secondary belly/shell/wings/markings, `c3` accent crest/fins/flames/claws/spots, `eye` eye/detail).
- **Zero invented colors:** Normal and Shiny palettes MUST match the canonical Pokémon colors (verified against official lit PokéAPI Normal & Shiny sprites).
- **Zero corrupted Shiny swaps:**
  - Never overwrite a curated palette with noisy 3D shadow pixels (`v < 0.22`) or a wrong hue family (`Δhue > 0.10`).
  - Every Shiny variant MUST visibly show the real canonical Shiny color shift (e.g. Mewtwo green tail, Rayquaza jet-black body, Wooper vivid pink body, Clodsire dark purple-slate body, Dondozo white body + yellow whiskers, Magearna Original Ultra Ball black/gold/white).
  - Never collapse two different body parts into identical shades when they are distinct in canon.

## 4. Regional Forms, Costumes, Megas & Gigantamax Rules
- **100% Catalog Coverage:** Every ID in `pokedex.ts`, `pokemonForms.ts` (including native forms, 28 Unown, 20 Vivillon, 2 Magearna, 63 Alcremie), `costumes.ts` (both `RAW_COSTUMES` and extra/event costumes like `WINTER_2026_COSTUMES`), `megaGigaDex.ts` (including grouped parent IDs), and `trainerAvatars.ts` MUST have generated, XML-valid Normal & Shiny SVGs.
- **Regional Costumes:** Any costume belonging to a regional variant (e.g. `c-194-paldea-winter-2026` Paldean Wooper, `c-77-galarian-...`, `c-263-galarian-...`) MUST render on top of that regional form's body and palette, NEVER the base region.
- **Fitted, Detailed Costumes:** Costume accessories (Winter Attire holiday hats/scarves/wreaths/snowflakes, Party Hats, Witch Hats, Flower Crowns, Sunglasses, Bows, Balloons, Clones) must be anchored cleanly to the creature's head/neck/body with crisp cel-shading and zero floating artifacts.

## 5. Verification Workflow (Mandatory)
1. Run `python3 scripts/audit_v4_sprites.py` — **0 missing catalog IDs**, **0 XML errors**, **0 identical Normal/Shiny pairs**, **0 critical/poor primitive failures**, **0 palette hue mismatches**.
2. Render high-resolution Normal + Shiny contact sheets for every modified batch and visually inspect 1-by-1 via `read_file`. Any creature that looks off in silhouette, proportions, or colors is rebuilt immediately.
