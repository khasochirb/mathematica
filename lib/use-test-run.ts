"use client";

import { useCallback, useEffect, useState } from "react";

/**
 * One sitting of a test, kept in localStorage so a refresh or a closed tab
 * loses nothing. `key` is null while the page does not know it yet (signed-in
 * user still loading); nothing is read or written until it does.
 *
 * Storage failures (private mode, full disk) degrade to memory only: a test
 * in front of a student must never break over them.
 */
export default function useTestRun<T extends object>(key: string | null, fresh: T) {
  const [run, setRun] = useState<T>(fresh);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    if (!key) return;
    let saved: T | null = null;
    try {
      const raw = localStorage.getItem(key);
      const parsed = raw ? JSON.parse(raw) : null;
      if (parsed && typeof parsed === "object") saved = { ...fresh, ...parsed };
    } catch {
      saved = null;
    }
    setRun(saved ?? fresh);
    setReady(true);
    // `fresh` is a module constant at every call site.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);

  const update = useCallback(
    (patch: Partial<T> | ((prev: T) => Partial<T>)) => {
      setRun((prev) => {
        const next = { ...prev, ...(typeof patch === "function" ? patch(prev) : patch) };
        try {
          if (key) localStorage.setItem(key, JSON.stringify(next));
        } catch {
          // memory only
        }
        return next;
      });
    },
    [key],
  );

  const reset = useCallback(() => {
    try {
      if (key) localStorage.removeItem(key);
    } catch {
      // memory only
    }
    setRun(fresh);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);

  return { run, ready, update, reset };
}

/** Add or remove one value: the flags of a sitting. */
export function toggle<V>(list: readonly V[], value: V): V[] {
  return list.includes(value) ? list.filter((v) => v !== value) : [...list, value];
}

/** How long a part took, never more than it was allowed. */
export function elapsed(startedAt: number | null, minutes: number | null): number {
  if (!startedAt) return 0;
  const ms = Date.now() - startedAt;
  return minutes === null ? ms : Math.min(ms, minutes * 60 * 1000);
}
