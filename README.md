# Wasu Srimongkol portfolio

Static export of the public portfolio from WordPress, prepared for https://xwasu94.github.io/.

HTML, CSS and JavaScript are exported from the local site. Images and fonts are verified against SHA-256 hashes of the local copies before being imported into this repository. After import the published site is independent of WordPress and xwasu.com hosting. Google Drive and other external media embeds retain their original providers.

Publishing is handled by `.github/workflows/pages.yml`. WordPress databases, configuration, PHP files, private backups and admin files are excluded.

Three links already returned 404 in the original site: `pickled-fish`, `flavour-enhancers`, and `tax-online`. Their broken navigation links are disabled in the static export.
