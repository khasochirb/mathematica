"use client";

import { useState, useEffect, useRef } from "react";
import { Clock } from "lucide-react";

interface TestTimerProps {
  startTime: number;
  /** The time allowed; null for a test without a limit, which counts up. */
  durationMs: number | null;
  // Fires exactly once when the remaining time hits 0. Used by the test
  // runner to trigger auto-submit on expiry. The callback receives no
  // args; consumers use refs for the latest submit handler.
  onExpiry?: () => void;
}

function formatTime(ms: number): string {
  const totalSeconds = Math.floor(ms / 1000);
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;

  if (hours > 0) {
    return `${hours}:${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
  }
  return `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
}

export default function TestTimer({
  startTime,
  durationMs,
  onExpiry,
}: TestTimerProps) {
  const [elapsed, setElapsed] = useState(0);
  const expiredRef = useRef(false);
  const onExpiryRef = useRef(onExpiry);
  useEffect(() => {
    onExpiryRef.current = onExpiry;
  }, [onExpiry]);

  useEffect(() => {
    setElapsed(Date.now() - startTime);
    const interval = setInterval(() => {
      const next = Date.now() - startTime;
      setElapsed(next);
      if (durationMs !== null && !expiredRef.current && next >= durationMs) {
        expiredRef.current = true;
        onExpiryRef.current?.();
      }
    }, 1000);
    return () => clearInterval(interval);
  }, [startTime, durationMs]);

  const shown = durationMs === null ? elapsed : Math.max(0, durationMs - elapsed);
  const isLow = durationMs !== null && shown < 5 * 60 * 1000;

  // COUNTDOWN display: a test clock shows what is left, not what is spent —
  // count-up hides the deadline and lets a sitting run forever. Zero is the
  // moment onExpiry auto-submits, so the display never goes negative.
  return (
    <div
      role="timer"
      className="flex items-center gap-1.5 text-[15px] tabular shrink-0"
      style={{ color: isLow ? "var(--danger)" : "var(--fg-1)", fontWeight: 600 }}
    >
      <Clock className="w-4 h-4" />
      <span>{formatTime(shown)}</span>
    </div>
  );
}
