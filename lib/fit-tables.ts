import { useLayoutEffect, useRef } from "react";

/** The size, 1 or less, at which something this wide fits the room it has. */
export function fitZoom(width: number, room: number): number {
  return width > room && room > 0 ? Math.floor((room / width) * 100) / 100 : 1;
}

/**
 * Sets the tables of a statement smaller when they are wider than its column,
 * so they never run into the problem beside them. The printed sheets do the
 * same (components/pdf/PrintSheet.tsx).
 */
export function useFitTables<T extends HTMLElement>(statement: string) {
  const ref = useRef<T>(null);
  useLayoutEffect(() => {
    const el = ref.current;
    const tables = el ? Array.from(el.querySelectorAll<HTMLElement>(".text-table")) : [];
    if (!el || !tables.length) return;
    const fit = () => tables.forEach((t) => {
      t.style.removeProperty("zoom");
      const z = fitZoom(t.scrollWidth, el.clientWidth);
      if (z < 1) t.style.setProperty("zoom", String(z));
    });
    fit();
    // Fires on a resize of the column, and once more when it is first shown.
    let last = el.clientWidth;
    const seen = new ResizeObserver(() => {
      if (el.clientWidth !== last) { last = el.clientWidth; fit(); }
    });
    seen.observe(el);
    // The book font arrives after the first paint and is not the same width.
    let gone = false;
    document.fonts?.ready.then(() => { if (!gone) fit(); });
    return () => { gone = true; seen.disconnect(); };
  }, [statement]);
  return ref;
}
