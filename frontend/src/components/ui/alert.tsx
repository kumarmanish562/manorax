import * as React from "react";
import { cn } from "@/lib/utils";

export function Alert({
  className,
  variant = "default",
  ...props
}: React.HTMLAttributes<HTMLDivElement> & { variant?: "default" | "destructive" | "warning" }) {
  const variantClasses =
    variant === "destructive"
      ? "border-destructive/50 bg-destructive/10 text-destructive"
      : variant === "warning"
        ? "border-warning/50 bg-warning/10 text-warning"
        : "border-border bg-card text-foreground";

  return (
    <div
      role="alert"
      className={cn("relative w-full rounded-lg border px-4 py-3 text-sm", variantClasses, className)}
      {...props}
    />
  );
}

export function Separator({ className }: { className?: string }) {
  return <div role="separator" className={cn("h-px w-full bg-border", className)} />;
}

export function Skeleton({ className }: { className?: string }) {
  return <div className={cn("animate-pulse rounded-md bg-muted", className)} />;
}
