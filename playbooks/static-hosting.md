# Static hosting playbook — Apache, Nginx, CDN and manual deployment

Status: draft guidance; no executable universal config. Use [release standard](../standards/release.md), actual platform/version, current authorized host configuration and team/DevOps instructions. Generate project-specific config only after verifying prerequisites. Do not install every alternative simultaneously.

## Choose a hosting profile

| Profile | Appropriate when | Deliverable and checks |
|---|---|---|
| Apache with per-directory overrides | Actual host uses Apache, document root known, mod_rewrite and required AllowOverride permissions confirmed | Project-specific .htaccess in root only if supported/authorized; verify actual rules, directory index and ErrorDocument behavior |
| Apache managed vhost | Operator manages server config or overrides unavailable | Scoped vhost change proposal outside public root; operator reviews/tests and applies |
| Nginx static origin | Actual Nginx server config is managed by authorized operator | Scoped server/location configuration or patch outside root; verify try_files, index and error_page behavior |
| CDN/reverse proxy + origin | Actual host uses Cloudflare or another proxy | Document edge vs origin responsibility, DNS/TLS, redirect/cache/access rules; do not assume proxy replaces origin config |
| Managed static host or unknown | Platform provides its own routing or is not confirmed | Use platform-supported mapping and real checks; conditional instructions only if unknown |

Apache: verify rewrite context, permitted directives, directory-index behavior and original external request (for example THE_REQUEST where appropriate) before implementing explicit index.html redirects. Internal DirectoryIndex rewrites must not trigger redirects back to the same route. Use correct document-root-relative matching. .htaccess is not an Nginx config; do not assume Apache honors it. Nginx: use actual server_name and root context; design explicit canonical redirects for known aliases, use appropriate try_files and index handling for existing files/directories, and preserve real error status via error_page. Do not use SPA catch-all to index.html for a multipage static site. Syntax-check applicable config (such as apachectl configtest or nginx -t) with authorized operator where supported; syntax check alone does not establish effective routing. Avoid running service reloads without specific authority.

Cloudflare: confirm edge and origin scheme, certificate validity, actual DNS/proxy state and redirect rules. Prefer validated encrypted origin connection (Full (strict) where supported and correctly provisioned); do not downgrade TLS to hide a misconfiguration. Flexible plus origin HTTP-to-HTTPS redirects can cause a loop. Coordinate Always Use HTTPS/redirect rules with origin rules and preserve queries. Verify real edge responses, caching and access controls; no global changes or purges without authority. Do not trust arbitrary forwarded headers from untrusted clients; use actual trusted proxy configuration.

## Synthetic route contract

This is an illustrative expected behavior matrix for a fictional site example.test with routes / and /topic/. Replace with actual verified domain/routes and legitimate legacy map. Not a tested configuration.

| Request | Expected first response / final result |
|---|---|
| https://example.test/ | 200, canonical self |
| http://example.test/ | 301/308 to https://example.test/ |
| https://www.example.test/topic/ (configured alias) | 301/308 to https://example.test/topic/ |
| https://example.test/index.html | 301/308 to / |
| https://example.test/topic/index.html | 301/308 to /topic/ |
| https://example.test/topic.html (approved equivalent) | 301/308 to /topic/ |
| https://example.test/topic | 301/308 to /topic/ |
| https://example.test/topic.html?ref=example (legitimate parameter) | 301/308 to /topic/?ref=example |
| https://example.test/topic/ | 200, no normalization loop |
| https://example.test/assets/style.css (existing asset) | 200, CSS, no page-path rewriting |
| https://example.test/missing.html (no equivalent) | 404, not redirected to home |
| https://example.test/assets/missing.css | 404, not HTML success |

Prefer one redirect directly to final canonical where actual layers allow; document unavoidable safe chain rather than claiming single-hop behavior. Verify explicit index requests do not create loops when the directory index is resolved internally. For host variants confirm DNS and certificates; unavailable aliases are a prerequisite issue, not verified redirects. Record genuine production behavior separately from isolated tests. For existing routes use approved migration mapping; do not add blanket redirects.

## Manual GitLab / site-management handoff

The supported generic manual path is: inspect actual team instructions and approved project mapping; prepare exact package; operator confirms repository/branch, environment, document root, actual deployment variables and pipeline; transfer only authorized content using approved workflow; operator runs deployment after approval; record actual commit/pipeline evidence and verify final HTTP behavior. DNS and TLS changes remain separate authorized manual tasks if necessary. Where SEO Site Manager is used, inspect its actual version/workflow and verify package compatibility before giving specific steps. No mandatory API, new CI pipeline, automatic SSH integration, or assumed infrastructure identifiers. No real company deployment guide was supplied or inspected for this draft. Adapt to verified team instructions; do not claim compatibility has already been tested.
