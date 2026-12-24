import { Navigate, Outlet } from "react-router-dom";
import { LoadingState } from "@/components/common/StatePanels";
import { useAuth } from "@/features/auth/AuthProvider";

export function ProtectedRoute() {
  const { status } = useAuth();

  if (status === "loading") {
    return (
      <div className="flex min-h-screen items-center justify-center bg-background p-6">
        <div className="w-full max-w-md">
          <LoadingState label="Verifying authenticated owner session" />
        </div>
      </div>
    );
  }

  if (status === "unauthenticated") {
    return <Navigate to="/login" replace />;
  }

  return <Outlet />;
}
