import React, { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState } from "react";
import { ManoraxApiClient } from "@/lib/api-client";

export type AuthStatus = "loading" | "authenticated" | "unauthenticated";

export interface AuthContextValue {
  status: AuthStatus;
  expiresAt: string | null;
  apiClient: ManoraxApiClient;
  bootstrap: (bootstrapCode: string) => Promise<void>;
  logout: () => Promise<void>;
  refreshSession: () => Promise<void>;
}

const AuthContext = createContext<AuthContextValue | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [status, setStatus] = useState<AuthStatus>("loading");
  const [expiresAt, setExpiresAt] = useState<string | null>(null);
  const csrfTokenRef = useRef<string | null>(null);

  const clearInMemorySession = useCallback(() => {
    csrfTokenRef.current = null;
    setExpiresAt(null);
    setStatus("unauthenticated");
  }, []);

  const apiClient = useMemo(
    () =>
      new ManoraxApiClient({
        getCsrfToken: () => csrfTokenRef.current,
        onUnauthorized: clearInMemorySession,
      }),
    [clearInMemorySession],
  );

  const refreshSession = useCallback(async () => {
    const controller = new AbortController();
    try {
      const session = await apiClient.getSession(controller.signal);
      csrfTokenRef.current = session.csrf_token;
      setExpiresAt(session.expires_at);
      setStatus("authenticated");
    } catch {
      clearInMemorySession();
    }
  }, [apiClient, clearInMemorySession]);

  useEffect(() => {
    const controller = new AbortController();
    apiClient
      .getSession(controller.signal)
      .then((session) => {
        csrfTokenRef.current = session.csrf_token;
        setExpiresAt(session.expires_at);
        setStatus("authenticated");
      })
      .catch((err: unknown) => {
        if (err instanceof DOMException && err.name === "AbortError") {
          return;
        }
        clearInMemorySession();
      });

    return () => controller.abort();
  }, [apiClient, clearInMemorySession]);

  const bootstrap = useCallback(
    async (bootstrapCode: string) => {
      const result = await apiClient.bootstrapSession({ bootstrap_code: bootstrapCode });
      // Retain only session-bound CSRF token in memory; HttpOnly cookie holds session identity.
      csrfTokenRef.current = result.csrf_token;
      setExpiresAt(result.expires_at);
      setStatus("authenticated");
    },
    [apiClient],
  );

  const logout = useCallback(async () => {
    await apiClient.logout();
    clearInMemorySession();
  }, [apiClient, clearInMemorySession]);

  const value = useMemo<AuthContextValue>(
    () => ({
      status,
      expiresAt,
      apiClient,
      bootstrap,
      logout,
      refreshSession,
    }),
    [status, expiresAt, apiClient, bootstrap, logout, refreshSession],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used within AuthProvider");
  }
  return ctx;
}
