import { Navigate, Route, Routes } from "react-router-dom";
import { AppShell } from "@/components/layout/AppShell";
import { AuditPage } from "@/features/audit/AuditPage";
import { LoginPage } from "@/features/auth/LoginPage";
import { ProtectedRoute } from "@/features/auth/ProtectedRoute";
import { DashboardPage } from "@/features/dashboard/DashboardPage";
import { RunDetailPage } from "@/features/executions/RunDetailPage";
import { RunsPage } from "@/features/executions/RunsPage";
import { RepairCenterPage } from "@/features/repairs/RepairCenterPage";
import { RepairProposalPage } from "@/features/repairs/RepairProposalPage";
import { VerificationPage } from "@/features/verification/VerificationPage";
import { WorkflowDetailPage } from "@/features/workflows/WorkflowDetailPage";
import { WorkflowsPage } from "@/features/workflows/WorkflowsPage";
import { NotFoundPage, SettingsPage } from "@/pages/PlaceholderPages";

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route element={<ProtectedRoute />}>
        <Route element={<AppShell />}>
          <Route index element={<DashboardPage />} />
          <Route path="/workflows" element={<WorkflowsPage />} />
          <Route path="/workflows/:workflowId" element={<WorkflowDetailPage />} />
          <Route path="/runs" element={<RunsPage />} />
          <Route path="/runs/:runId" element={<RunDetailPage />} />
          <Route path="/repairs" element={<RepairCenterPage />} />
          <Route path="/repairs/:proposalId" element={<RepairProposalPage />} />
          <Route path="/verification" element={<VerificationPage />} />
          <Route path="/audit" element={<AuditPage />} />
          <Route path="/settings" element={<SettingsPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
