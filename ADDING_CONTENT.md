# Adding verified content

1. Edit bilingual records in data/projects.json. `status` must match the evidence: prototype, alpha, documented, archive, research.
2. Use actual development captures with no personal data. Optimize to WebP; provide NAME.webp (up to 1600px) and NAME-small.webp (up to 760px) under public/assets/media. Set cover to NAME and gallery to matching names.
3. Add author, original source, license, modifications and known uncertainties to IMAGE_SOURCES.md and the public credits in build.mjs. Do not infer third-party rights from possession of a file.
4. Populate `pdf` / `verify` in data/certificates.json only with authorized public files and authentic verification URLs. Do not copy private PDFs or identity documents into public/.
5. Run npm run build, python qa.py, then browser checks for RU/EN, mobile, keyboard navigation, filters and architecture disclosures. Commit and publish through the existing main workflow.

Old project filenames and social destinations must remain available. Do not replace product pages with modal windows. Do not claim tests of a product merely because its website page works.
