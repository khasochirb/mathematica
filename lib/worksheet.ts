// The worksheet generator's picking logic: one topic choice in, up to six
// different sheets out.
//
// Problem k on sheet 1 and problem k on sheet 2 are the same KIND of problem
// (same form) with different numbers, and no problem is used twice anywhere in
// the set. Every pick is a pure function of the seed, so each sheet can be
// rendered on its own request and still belong to the same set.
//
// Client-safe: no corpus import (the dialog uses maxSheets on counts alone).

import type { BankForm, BankTopic } from "@/lib/problem-bank";
import { unitForms } from "@/lib/problem-bank";

export const MAX_SHEETS = 6;
export const COUNT_CHOICES = [10, 15, 20, 30] as const;
export const DEFAULT_COUNT = 20;
/** The problem-bank PDF: many short problems, two columns, no answer boxes. */
export const BANK_COUNT_CHOICES = [40, 60, 80, 100] as const;
export const DEFAULT_BANK_COUNT = 60;

export type Pick = { form: BankForm; vi: number };

/** What the dialog needs to know about a subject: names and pool sizes. */
export type CatalogUnit = {
  id: string;
  title: string;
  titleMn: string | null;
  /** Distinct problems in each problem type. */
  pools: number[];
};
export type CatalogSubject = {
  slug: string;
  title: string;
  titleMn: string;
  units: CatalogUnit[];
};

/**
 * Indices of a form's variants, minus any problem already in `seen`. One `seen`
 * runs across a whole selection: two types sometimes share a problem.
 */
function distinctVariants(form: BankForm, seen: Set<string>): number[] {
  return form.variants.flatMap((v, i) => {
    // A figure or the options can carry the difference between two problems.
    const k = JSON.stringify([v.statement, v.geoFigure ?? v.figure ?? null, v.options]);
    if (seen.has(k)) return [];
    seen.add(k);
    return [i];
  });
}

export function catalogSubject(topic: BankTopic, mn: BankTopic | null): CatalogSubject {
  const mnTitle = new Map((mn?.units ?? []).map((u) => [u.id, u.title]));
  const seen = new Set<string>();
  return {
    slug: topic.slug,
    title: topic.title,
    titleMn: topic.titleMn || topic.title,
    units: topic.units.map((u) => ({
      id: u.id,
      title: u.title,
      titleMn: mnTitle.get(u.id) ?? null,
      pools: unitForms(topic, u.id).map((f) => distinctVariants(f, seen).length),
    })),
  };
}

/** How many sheets of `count` problems a pool can fill with no repeats. */
export function maxSheets(pools: number[], count: number): number {
  for (let n = MAX_SHEETS; n > 0; n--) {
    if (pools.reduce((s, p) => s + Math.floor(p / n), 0) >= count) return n;
  }
  return 0;
}

// mulberry32: small, seedable, the same on every machine.
export function rng(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffle<T>(xs: T[], r: () => number): T[] {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(r() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

const partRank = (f: BankForm) => (f.part === "Challenge" ? "~" : f.part ?? "");

/**
 * Slots for a part authored by kind: a sheet meets as many different kinds as
 * it has problems, in the part's own order, and other sheets get the same
 * kinds with other numbers. A kind comes back only when they have run out.
 */
function kindSlots(form: BankForm, pool: number[], n: number, sheets: number, r: () => number) {
  const kindOf = (vi: number) => form.variants[vi].kind!;
  const kinds = Array.from(new Set(pool.map(kindOf)));
  const left = new Map(kinds.map((k) => [k, shuffle(pool.filter((vi) => kindOf(vi) === k), r)]));
  const chosen = new Map<string, number[]>(kinds.map((k) => [k, []]));
  let need = n * sheets;
  while (need > 0) {
    for (const k of shuffle(kinds, r)) {
      const take = left.get(k)!.splice(0, Math.min(need, sheets));
      chosen.get(k)!.push(...take);
      need -= take.length;
    }
  }
  const run = kinds.flatMap((k) => chosen.get(k)!);
  const has = Array.from({ length: sheets }, () => new Set<string>());
  return Array.from({ length: n }, (_, k) => {
    const group: number[] = [];
    const cands = run.slice(k * sheets, (k + 1) * sheets);
    // Sheets that already hold one of these kinds choose first.
    const clash = (i: number) => cands.filter((vi) => has[i].has(kindOf(vi))).length;
    for (const i of shuffle(has.map((_s, j) => j), r).sort((a, b) => clash(b) - clash(a))) {
      const at = Math.max(0, cands.findIndex((vi) => !has[i].has(kindOf(vi))));
      [group[i]] = cands.splice(at, 1);
      has[i].add(kindOf(group[i]));
    }
    return { form, k, group };
  });
}

/**
 * Sheets 0..sheets-1 of a set. Null when the pool cannot fill them without
 * repeating a problem (the dialog never offers that; the API refuses it).
 */
export function pickSheets(topic: BankTopic, unitIds: string[], count: number, sheets: number, seed: number): Pick[][] | null {
  const r = rng(seed);
  const pools = new Map<BankForm, number[]>();
  const seen = new Set<string>();
  // Per unit, its problem types ordered so that taking the first few still
  // spans easy to hard: levels interleaved, order inside a level shuffled.
  const queues = unitIds.map((id) => {
    const forms = unitForms(topic, id);
    for (const f of forms) pools.set(f, distinctVariants(f, seen));
    const byLevel = [1, 2, 3].map((l) => shuffle(forms.filter((f) => Math.min(3, Math.max(1, f.level || 1)) === l), r));
    const out: BankForm[] = [];
    for (let i = 0; out.length < forms.length; i++) for (const b of byLevel) if (b[i]) out.push(b[i]);
    return out;
  });
  const unitOrder = shuffle(queues.map((_, i) => i), r);

  // Deal question slots unit by unit, then type by type inside each unit.
  const share = new Map<BankForm, number>();
  const at = queues.map(() => 0);
  const room = (f: BankForm) => Math.floor(pools.get(f)!.length / sheets) - (share.get(f) ?? 0) > 0;
  // A part authored by kind gives each kind once before any part repeats one
  // (so a sheet has three challenge problems, not seven).
  const kindCount = (f: BankForm) => (f.variants[0]?.kind ? new Set(pools.get(f)!.map((vi) => f.variants[vi].kind)).size : Infinity);
  const fresh = (f: BankForm) => (share.get(f) ?? 0) < kindCount(f);
  let repeats = false;
  let left = count;
  while (left > 0) {
    let dealt = false;
    for (const u of unitOrder) {
      if (left === 0) break;
      const q = queues[u];
      for (let tries = 0; tries < q.length; tries++) {
        const f = q[at[u]++ % q.length];
        if (!room(f) || (!repeats && !fresh(f))) continue;
        share.set(f, (share.get(f) ?? 0) + 1);
        left--;
        dealt = true;
        break;
      }
    }
    if (!dealt) {
      if (repeats) return null;
      repeats = true;
    }
  }

  // Per type: `slots` groups of `sheets` problems, one problem per sheet.
  const slots: { form: BankForm; k: number; group: number[] }[] = [];
  for (const u of unitOrder) {
    for (const form of queues[u]) {
      const n = share.get(form) ?? 0;
      if (!n) continue;
      const pool = pools.get(form)!;
      let chosen: number[];
      if (form.variants[0]?.kind) {
        slots.push(...kindSlots(form, pool, n, sheets, r));
        continue;
      }
      if (form.part) {
        // A lettered part climbs from its first problem to its last. Take a
        // spread of the climb and give neighbours to different sheets, so
        // every sheet meets the same difficulty at the same place.
        const need = n * sheets;
        const drop = new Set(shuffle(pool.map((_, i) => i), r).slice(0, pool.length - need));
        chosen = pool.filter((_, i) => !drop.has(i));
      } else chosen = shuffle(pool, r).slice(0, n * sheets);
      for (let k = 0; k < n; k++) slots.push({ form, k, group: shuffle(chosen.slice(k * sheets, (k + 1) * sheets), r) });
    }
  }

  // One unit written in parts prints part by part. Everything else is a mixed
  // set, easier problems first, with neighbours of different kinds.
  const single = unitIds.length === 1 && slots.every((s) => !!s.form.part);
  const order = slots.map((s, i) => ({ s, i, tie: r() }));
  order.sort((a, b) =>
    single
      ? partRank(a.s.form) < partRank(b.s.form) ? -1 : partRank(a.s.form) > partRank(b.s.form) ? 1 : a.i - b.i
      : a.s.form.level - b.s.form.level || a.s.k - b.s.k || a.tie - b.tie,
  );
  return Array.from({ length: sheets }, (_, i) => order.map(({ s }) => ({ form: s.form, vi: s.group[i] })));
}

/**
 * The sibling to show when a student asks for a similar problem: any other
 * variant of the form, or, where a form climbs in difficulty (lettered parts),
 * one of the nearest in kind and difficulty.
 */
export function similarVariant(form: BankForm, idx: number, rand: () => number = Math.random): number {
  const others = form.variants.map((_, i) => i).filter((i) => i !== idx);
  if (others.length === 0) return idx;
  const cur = form.variants[idx];
  let pool = others;
  const twins = cur.kind ? others.filter((i) => form.variants[i].kind === cur.kind) : [];
  if (twins.length) pool = twins;
  else if (form.part) {
    const gap = (i: number) =>
      Math.abs((form.variants[i].difficulty ?? 3) - (cur.difficulty ?? 3)) + (form.variants[i].type === cur.type ? 0 : 1);
    pool = [...others].sort((a, b) => gap(a) - gap(b) || Math.abs(a - idx) - Math.abs(b - idx)).slice(0, 4);
  }
  return pool[Math.floor(rand() * pool.length)];
}
