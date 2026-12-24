import { useCallback, useEffect, useState } from "react";
import type { HealthConnectionState } from "@/components/common/StatusBadge";
import { useAuth } from "@/features/auth/AuthProvider";

export function useBackendHealth(pollIntervalMs = 30_000) {
  const { apiClient } = useAuth();
  const [healthState, setHealthState] = useState<HealthConnectionState>("checking");
  const [schemaVersion, setSchemaVersion] = useState<string | undefined>(undefined);

  const checkHealth = useCallback(
    async (signal?: AbortSignal) => {
      try {
        const res = await apiClient.getHealth(signal);
        if (res.status === "ok" && typeof res.schema_version === "string") {
          setHealthState("connected");
          setSchemaVersion(res.schema_version);
        } else {
          setHealthState("unexpected");
          setSchemaVersion(undefined);
        }
      } catch (err: unknown) {
        if (err instanceof DOMException && err.name === "AbortError") {
          return;
        }
        setHealthState("disconnected");
        setSchemaVersion(undefined);
      }
    },
    [apiClient],
  );

  useEffect(() => {
    const controller = new AbortController();
    void checkHealth(controller.signal);

    const timer = window.setInterval(() => {
      void checkHealth(controller.signal);
    }, pollIntervalMs);

    return () => {
      controller.abort();
      window.clearInterval(timer);
    };
  }, [checkHealth, pollIntervalMs]);

  return {
    healthState,
    schemaVersion,
    refresh: () => void checkHealth(),
  };
}
