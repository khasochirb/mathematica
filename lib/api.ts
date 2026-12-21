import type { EraseScope } from "./data-erase";

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "";
const TOKEN_KEY = "mp_token";

// ---------------------------------------------------------------------------
// Token storage seam. On the web the access token lives in the JS-readable
// `mp_token` cookie (unchanged). Inside the Capacitor native shell it lives in
// @capacitor/preferences (OS-backed secure-ish storage) instead — reached via
// the runtime-injected `window.Capacitor` global so the WEB bundle never
// imports Capacitor. Preferences is async but these three functions are called
// synchronously everywhere, so native reads come from an in-memory cache that
// hydrateNativeToken() seeds once on app boot. The HttpOnly refresh cookie is
// untouched in both cases (it works in the remote-URL WebView).
// ---------------------------------------------------------------------------
type NativePreferences = {
  get(o: { key: string }): Promise<{ value: string | null }>;
  set(o: { key: string; value: string }): Promise<void>;
  remove(o: { key: string }): Promise<void>;
};
type CapacitorGlobal = {
  isNativePlatform?: () => boolean;
  Plugins?: { Preferences?: NativePreferences };
};
function capacitor(): CapacitorGlobal | undefined {
  return (globalThis as { Capacitor?: CapacitorGlobal }).Capacitor;
}
export function isNativeShell(): boolean {
  return capacitor()?.isNativePlatform?.() === true;
}

let nativeTokenCache: string | null = null;

export function getMpToken(): string | null {
  if (isNativeShell()) return nativeTokenCache;
  if (typeof document === "undefined") return null;
  const match = document.cookie.match(/mp_token=([^;]+)/);
  return match ? match[1] : null;
}

export function setToken(token: string) {
  if (isNativeShell()) {
    nativeTokenCache = token;
    void capacitor()?.Plugins?.Preferences?.set({ key: TOKEN_KEY, value: token });
    return;
  }
  const maxAge = 60 * 60 * 24 * 7; // 7 days
  // Secure in production so the bearer token never rides a plaintext http://
  // request (shared school/family Wi-Fi). Gated on NODE_ENV — mirrors the
  // refresh cookie in lib/auth-cookies.ts — so local http dev still works.
  const secure = process.env.NODE_ENV === "production" ? "; Secure" : "";
  document.cookie = `mp_token=${token}; path=/; max-age=${maxAge}; SameSite=Lax${secure}`;
}

// Clears only the JS-readable access token. On web the refresh-token cookie is
// HttpOnly and must be cleared by the server via /api/auth/logout.
export function clearToken() {
  if (isNativeShell()) {
    nativeTokenCache = null;
    void capacitor()?.Plugins?.Preferences?.remove({ key: TOKEN_KEY });
    return;
  }
  document.cookie = "mp_token=; path=/; max-age=0";
}

// Native-only: seed the in-memory token cache from Preferences on app boot, so
// the synchronous getMpToken() returns a persisted session before the first
// setToken(). No-op on web (returns null immediately). Call once at startup.
export async function hydrateNativeToken(): Promise<string | null> {
  if (!isNativeShell()) return null;
  try {
    const res = await capacitor()?.Plugins?.Preferences?.get({ key: TOKEN_KEY });
    nativeTokenCache = res?.value ?? null;
  } catch {
    nativeTokenCache = null;
  }
  return nativeTokenCache;
}

// Decode JWT payload (second base64url segment). Returns null on malformed input.
// Roll-our-own to avoid pulling a JWT lib for one field; we do no signature validation here.
export function decodeJwtExpSeconds(token: string): number | null {
  const parts = token.split(".");
  if (parts.length !== 3) return null;
  try {
    const b64 = parts[1].replace(/-/g, "+").replace(/_/g, "/");
    const padded = b64 + "=".repeat((4 - (b64.length % 4)) % 4);
    const payload = JSON.parse(atob(padded));
    return typeof payload.exp === "number" ? payload.exp : null;
  } catch {
    return null;
  }
}

export async function fetchWithAuth(path: string, init?: RequestInit): Promise<Response> {
  const token = getMpToken();
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...(init?.headers as Record<string, string> ?? {}),
  };
  return fetch(`${API_BASE}${path}`, { ...init, headers });
}

async function apiCall<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetchWithAuth(path, init);
  const json = await res.json();
  if (!res.ok) throw new Error(json.error ?? "Request failed");
  // Defensive backstop, NOT the canonical error path. Catches malformed
  // server responses (2xx without `data`) so they fail loud instead of
  // returning undefined and crashing downstream as a confusing TypeError.
  // The original instance — register route returning 200 { error } on
  // email-confirmation-required — goes away in the P1 fix below; this
  // guard stays to catch any future contract drift.
  if (!json || typeof json !== "object" || !("data" in json)) {
    throw new Error(json?.error ?? "Malformed response (missing data field)");
  }
  return json.data as T;
}

export const api = {
  auth: {
    register: (body: { email: string; password: string; username: string; displayName: string }) =>
      apiCall<
        | { needsConfirmation: true; email: string }
        | { user: User; accessToken: string }
      >("/api/auth/register", {
        method: "POST",
        body: JSON.stringify(body),
      }),
    login: (body: { identifier: string; password: string }) =>
      apiCall<{ user: User; accessToken: string }>("/api/auth/login", {
        method: "POST",
        body: JSON.stringify(body),
      }),
    me: () =>
      apiCall<User & { xpCurrentLevel: number; xpNextLevel: number }>(
        "/api/auth/me",
      ),
    refresh: () =>
      apiCall<{ accessToken: string }>("/api/auth/refresh", {
        method: "POST",
      }),
    logout: () =>
      apiCall<{ ok: true }>("/api/auth/logout", {
        method: "POST",
      }),
    resend: (body: { email: string }) =>
      apiCall<{ ok: true }>("/api/auth/resend", {
        method: "POST",
        body: JSON.stringify(body),
      }),
  },
  topics: {
    list: () => apiCall<TopicTree[]>("/api/topics"),
  },
  problems: {
    next: (topicId: string, sessionId: string) =>
      apiCall<Problem>(`/api/problems/next?topicId=${topicId}&sessionId=${sessionId}`),
  },
  sessions: {
    create: (body: { mode: string; topicIds?: string[]; problemCount?: number }) =>
      apiCall<{ sessionId: string; firstProblem: Problem }>("/api/sessions", {
        method: "POST",
        body: JSON.stringify(body),
      }),
    complete: (id: string, todayDate: string) =>
      apiCall<SessionResult>(`/api/sessions/${id}/complete`, {
        method: "POST",
        body: JSON.stringify({ todayDate }),
      }),
  },
  answers: {
    submit: (body: { sessionId: string; problemId: string; userAnswer: string; timeTakenMs: number; hintsUsed?: number }) =>
      apiCall<AnswerResult>("/api/answers", { method: "POST", body: JSON.stringify(body) }),
  },
  progress: {
    all: () => apiCall<TopicProgress[]>("/api/progress"),
    weakTopics: () => apiCall<TopicProgress[]>("/api/progress/weak-topics"),
  },
  streaks: {
    get: () => apiCall<StreakData>("/api/streaks"),
  },
  achievements: {
    all: () => apiCall<AchievementWithStatus[]>("/api/achievements"),
  },
  subscription: {
    status: () =>
      apiCall<{
        isSubscribed: boolean;
        dailyProblemsUsed: number;
        dailyProblemsLimit: number;
        remainingToday: number | null;
      }>("/api/subscription/status"),
    // NOTE: /api/subscription/activate is admin-only (ADMIN_ACTIVATION_KEY
    // header) and deliberately has no client binding — activation happens
    // after out-of-band payment, never from the browser.
  },
  contact: {
    send: (body: {
      name: string;
      email: string;
      subject?: string;
      message: string;
      lang?: string;
    }) =>
      apiCall<{ success: boolean }>("/api/contact", {
        method: "POST",
        body: JSON.stringify(body),
      }),
  },
  waitlist: {
    join: (body: { email: string; source: string; interestedExams?: string[] }) =>
      apiCall<{ success: boolean }>("/api/waitlist", {
        method: "POST",
        body: JSON.stringify(body),
      }),
  },
  events: {
    track: (body: { name: string; properties?: Record<string, unknown> }) =>
      apiCall<{ success: boolean }>("/api/events", {
        method: "POST",
        body: JSON.stringify(body),
      }).catch(() => ({ success: false })),
  },
  attempts: {
    // Scoped erase of the server-side answer history. The client names a
    // scope; the server derives the row filter and applies it to the JWT
    // subject's rows only (app/api/attempts/erase/route.ts explains why the
    // browser may no longer build this delete itself).
    erase: (body: { scope: EraseScope }) =>
      apiCall<{
        attemptsDeleted: number;
        section2Deleted: number;
        refinementLoopsDeleted: number;
        learningRowsDeleted?: number;
        /** Rows still matching the scope after the delete. Must be 0. */
        residual: number;
      }>("/api/attempts/erase", { method: "POST", body: JSON.stringify(body) }),
  },
  account: {
    // Deletes the whole account and everything attached to it. Requires the
    // password re-entered — the Bearer token is JS-readable, and this is the
    // one action that cannot be undone. The server verifies the erase was
    // complete and returns a per-table receipt.
    delete: (body: { password: string }) =>
      apiCall<{
        deleted: true;
        userId: string;
        removed: Array<{ table: string; what: string; rule: string; rows: number }>;
        residual: number;
      }>("/api/account/delete", {
        method: "POST",
        body: JSON.stringify({ ...body, confirm: "DELETE" }),
      }),
  },
  section2: {
    submitAttempts: (body: {
      sessionId: string;
      testKey: string;
      attempts: Array<{
        source: string;
        slotAnswers: Record<string, string>;
      }>;
    }) =>
      apiCall<{
        ok: true;
        attempts: number;
        totalEarned: number;
        totalMax: number;
      }>("/api/section2/attempts", {
        method: "POST",
        body: JSON.stringify(body),
      }),
    getAttempts: (sessionId: string, testKey: string) =>
      apiCall<{
        attempts: Array<{
          test_key: string;
          problem: string;
          subproblem: number;
          slot_answers: Record<string, string>;
          is_correct: boolean;
          points_earned: number;
          points_max: number;
        }>;
      }>(
        `/api/section2/attempts?sessionId=${encodeURIComponent(sessionId)}&testKey=${encodeURIComponent(testKey)}`,
      ),
  },
};

// ─── Types ────────────────────────────────────────────────────────

export interface User {
  id: string;
  email: string;
  username: string;
  displayName: string;
  avatarUrl: string | null;
  globalLevel: number;
  globalXp: number;
  // Teacher-provisioned personalization (migration 008). Null for
  // self-signup accounts. `focusHref` links the "Focus on this" shortcut.
  grade?: string | null;
  focus?: string | null;
  focusHref?: string | null;
}

export interface TopicTree {
  id: string;
  name: string;
  slug: string;
  children?: TopicTree[];
}

export interface Problem {
  id: string;
  topicId: string;
  difficulty: number;
  question: string;
  questionMeta: { format: "latex" | "plain"; expression?: string } | null;
  answerType: "NUMERIC" | "MCQ" | "TEXT" | "NUMERIC_RANGE";
  options: string[] | null;
  hints: string[];
  explanation: string | null;
}

export interface AnswerResult {
  isCorrect: boolean;
  correctAnswer: string;
  explanation: string | null;
  xpDelta: number;
}

export interface SessionResult {
  sessionXp: number;
  totalXp: number;
  levelBefore: number;
  levelAfter: number;
  leveledUp: boolean;
  currentStreak: number;
  newAchievements: Array<{ slug: string; name: string; xpReward: number }>;
  totalCorrect: number;
  totalQuestions: number;
  accuracyPct: number;
}

export interface TopicProgress {
  topicId: string;
  recentAccuracy: number;
  totalAttempts: number;
  currentDifficulty: number;
  weaknessScore: number;
  topicXp: number;
  topicLevel: number;
  nextReviewAt: string;
  topic: { name: string; slug: string };
}

export interface StreakData {
  currentStreak: number;
  longestStreak: number;
  lastActivityDate: string | null;
  streakFreezeCount: number;
  totalActiveDays: number;
}

export interface AchievementWithStatus {
  id: string;
  slug: string;
  name: string;
  description: string;
  iconKey: string;
  xpReward: number;
  category: string;
  threshold: number;
  earned: boolean;
  earnedAt: string | null;
}
