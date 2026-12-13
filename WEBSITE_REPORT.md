# NOMAD STUDIOS — Website Rebuild 2.0

Date: 2026-12-13. Static HTML/CSS/JavaScript with Node.js generation. No runtime dependencies, backend, paid services, camera access or analytics.

## Implemented

- Black/graphite editorial design, white typography and violet accents. Actual local development imagery replaces procedural game covers. Product accents and layouts vary: tea, road, death, warm LOVE ME, software archive and research.
- Homepage: cinematic hero, flagship, selected work, games/software catalogue with filters, experimental research, engineering, studio and contacts.
- 15 product/research URLs, Engineering Portfolio, credits, homepage and 404: 19 HTML files total. Existing six product filenames and all three social URLs preserved.
- NOMAD VR: actual capture → OpenCV/MediaPipe → calibration → NPP/1 UDP → custom OpenVR driver → SteamVR/application. Keyboard-operable component disclosures, animated data direction, separate mobile PCVR explanation and explicit limitations.
- CHOY KOMBAT: actual tea prototype, four-character gallery, modes and final sequences. Disabled combat features are not advertised as active.
- ABSOLUTE: DEATH: inspected local Babylon.js Alpha; historical Flax version explicitly distinguished. Skeleton/wings images selected with attribution; inherited throne/NPC screenshots omitted from the selected gallery.
- LOVE ME: source and reports inspected through Living Interaction; earlier-stage images labelled.
- Founder profile, nine supplied qualifications and data fields for authentic PDF/verification URLs. No personal PDFs, private contacts, date of birth or certificate IDs published.
- RU/EN interface, language persistence and explicit query override, mobile menu, project filters, lazy images, responsive WebP, self-hosted OFL fonts, favicon, per-project SEO/OG, sitemap, robots and direct .html URLs compatible with Pages reloads.
- Reduced-motion CSS and motion preference handling; keyboard focus outlines and skip link. No full accessibility conformance claim.

## Pages

index.html; nomad-vr.html; choy-kombat.html; ghost-driver.html; absolute-death.html; love-me.html; auto-pianist.html; auto-draw.html; ya-segodnya-smogu.html; no-mercy.html; false-awakening.html; roblox-projects.html; camera-motion-capture.html; computer-vision.html; ai-assisted-development.html; automation-systems.html; engineering.html; credits.html; 404.html.

## Validation

- npm run build: PASS, 18 public pages + 404.
- python qa.py: PASS, 414 local references, zero broken internal links, missing image files or missing metadata; 18 sitemap entries. Image alt text, dimensions and unique IDs checked.
- node --check: build.mjs and app.js PASS.
- Browser: all 19 pages at mobile 390px in RU and EN; all 19 at desktop 1440px in EN. One H1 and no page-level horizontal overflow in these checks. Dynamic strings match the active language.
- Mobile menu, filter and VR component controls checked in the browser. External platform availability is separate from internal link integrity.
- 14 source screenshots → 28 responsive WebP variants, about 1.8 MB total.

## Publication

Original URL: https://mamba001net-a11y.github.io/nomad-studios-website/ . Existing GitHub Pages main workflow retained. Backup: backup/pre-rebuild-2026-12-13 at original 7d61d17. Rebuild delivery branch: website/rebuild-2. Publication is confirmed only after the deployment succeeds and the live original URL is checked.

## Limits

- AUTO PIANIST, AUTO DRAW, Я сегодня смогу, NO MERCY, FALSE AWAKENING and Roblox collection lack confirmed current screenshot/source material in inspected folders. These have explicit archival records rather than invented capabilities, stacks, download links or product visuals.
- GHOST DRIVER images represent the NØMAD driving prototype, not a confirmed standalone title release.
- No verified project-specific video or public product download/source URL was found. Existing studio channels remain linked.
- Certificate verification URLs are not yet supplied; no false certification claim is made by the site.
- Some inherited game assets have provisional rights. See IMAGE_SOURCES.md and public credits; this is not a commercial game distribution license audit.
- Latest LOVE ME visual acceptance and some product-level hardware/game acceptance remain pending. Website testing does not establish product readiness.

## Browser-editor source delivery

Active source is website-v2.mjs with embedded project/certificate/social data, CSS_SOURCE and JS_SOURCE. build.mjs imports it. Four data/media-N.json bundles reconstruct responsive WebP at build time; no JSON media bundles are copied to the public site. Legacy content files remain for history. Ordinary Git credentials belonged to a different account; delivery uses the already-authorized owner session in GitHub web editor. No tokens were read, permissions changed, or account security settings modified.
