"use client";

import { useAuth } from "@/lib/auth-context";

/** Renders its children for signed-in students only (test PDFs need an account). */
export default function SignedInOnly({ children }: { children: React.ReactNode }) {
  const { user } = useAuth();
  return user ? <>{children}</> : null;
}
