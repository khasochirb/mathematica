import { readFileSync } from "node:fs";
import withSerwistInit from "@serwist/next";

// Primary-band renumber (2026-08-13): the band moved onto the ministry's
// grade labels, so every saved link into the old grade numbers is sent to
// where that exact content now lives. Generated from the spines by
// scripts/primary/build_renumber_redirects.py; asserted complete by
// scripts/verify-primary-renumber.test.ts.
const primaryRenumber = JSON.parse(
  readFileSync(new URL("./data/primary/renumber-redirects.json", import.meta.url), "utf-8"),
).redirects;

// Phase 0 unpublish (2026-08-14): IB, AP, the standalone topic courses and
// grades 6–7 leave navigation and go noindex, but every file stays in place —
// Same list the app reads through lib/unpublished.ts; this file cannot import
// TypeScript, hence the shared JSON. (IB, AP, the courses and grades 6–7 were
// republished on 2026-08-17 by deleting their lines from it — the whole point
// of unpublishing rather than deleting.)
const unpublishedPrefixes = JSON.parse(
  readFileSync(new URL("./data/unpublished-routes.json", import.meta.url), "utf-8"),
).prefixes;

// Service worker (PWA offline support). Compiles app/sw.ts → public/sw.js at
// build; disabled in `next dev` by default to avoid stale-cache confusion.
const withSerwist = withSerwistInit({
  swSrc: "app/sw.ts",
  swDest: "public/sw.js",
});

/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    // PDF export (app/api/pdf): the Lambda Chromium and Puppeteer must stay
    // real node_modules, not bundled, and Chromium's compressed binary is read
    // from disk at runtime, so it is traced into that one function explicitly.
    serverComponentsExternalPackages: ["@sparticuz/chromium", "puppeteer-core"],
    // The problem banks are read from disk (lib/bank-file.ts). Next traces them
    // by itself into the functions that read them; the ones that always run on
    // the server are also named here, so a tracing change cannot drop them.
    outputFileTracingIncludes: {
      "/math/print": ["./data/problembank/**", "./data/problembank-mn/**"],
      "/api/bank/mixed": ["./data/problembank/**", "./data/problembank-mn/**"],
      "/api/attempt": ["./data/problembank/**", "./data/problembank-mn/**"],
      "/api/pdf": ["./node_modules/@sparticuz/chromium/bin/**", "./data/problembank/**", "./data/problembank-mn/**"],
    },
  },
  images: {
    remotePatterns: [],
  },
  async headers() {
    // Unpublished areas: noindex at the header, which covers every nested
    // route in one place and does not touch a single content file. `nofollow`
    // stops the crawler walking deeper from any link that survives.
    const noindex = unpublishedPrefixes.flatMap((prefix) => [
      {
        source: prefix,
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: `${prefix}/:path*`,
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
    ]);
    // The SW and manifest must never be long-cached, or users get stuck on a
    // stale service worker after a deploy. _next/static keeps its immutable
    // content-hashed caching (handled by Next).
    return [
      ...noindex,
      {
        source: "/sw.js",
        headers: [{ key: "Cache-Control", value: "public, max-age=0, must-revalidate" }],
      },
      {
        source: "/manifest.webmanifest",
        headers: [{ key: "Cache-Control", value: "public, max-age=0, must-revalidate" }],
      },
      {
        // iOS requires the Apple App Site Association (deep links) served as
        // application/json; the file has no extension so set it explicitly.
        source: "/.well-known/apple-app-site-association",
        headers: [{ key: "Content-Type", value: "application/json" }],
      },
    ];
  },
  async redirects() {
    return [
      ...primaryRenumber,
      // /practice was the pre-hub practice landing: one page, ЭЕШ-only, behind
      // a sign-in wall, superseded by the four hubs. Removed on the owner's
      // explicit call (17 Aug 2026) because the home page's primary CTAs were
      // still landing students on it. Redirected rather than left to 404 — it
      // is linked from outside the repo and from old sessions. 302, not 301:
      // if /practice ever becomes a real hub chooser, a cached permanent
      // redirect would be very hard to take back.
      { source: "/practice", destination: "/practice/esh", permanent: false },
      // These two used to point at /practice, so they moved with it.
      { source: "/ai", destination: "/practice/esh", permanent: false },
      { source: "/ai/:path*", destination: "/practice/esh", permanent: false },
      { source: "/progress", destination: "/dashboard", permanent: false },
      { source: "/progress/:path*", destination: "/dashboard", permanent: false },
      // One report per hub, several doors. The pages at these paths only call
      // redirect(), and a production build prerendered them as a 307 with no
      // Location, so the Progress tab opened a crash screen (Dec 2026).
      { source: "/practice/esh/progress", destination: "/analytics", permanent: false },
      { source: "/practice/sat/progress", destination: "/sat-analytics", permanent: false },
      { source: "/practice/ib/progress", destination: "/ib-analytics", permanent: false },
      { source: "/eysh-analytics", destination: "/analytics", permanent: false },
      { source: "/upgrade", destination: "/", permanent: false },
      { source: "/upgrade/:path*", destination: "/", permanent: false },
      // /practice/esh/previous-years folded into /practice/esh/test?type=previous
      // during the ЭЕШ Hub IA refactor. 301 (permanent: true) because the route
      // is gone for good — preserves any external bookmarks / search links.
      {
        source: "/practice/esh/previous-years",
        destination: "/practice/esh/test?type=previous",
        permanent: true,
      },
      // /courses used to be the ЭЕШ topic overview, back when the school-math
      // hub at /math was called "General Math". Now that /math IS "Courses",
      // the ЭЕШ overview lives inside its own hub and /courses would be a
      // confusing second name for it. 301 — the old path is gone for good.
      {
        source: "/courses",
        destination: "/practice/esh/topics",
        permanent: true,
      },
    ];
  },
};

export default withSerwist(nextConfig);
