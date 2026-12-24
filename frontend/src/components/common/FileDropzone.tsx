import { useId, useRef, useState } from "react";
import { FileJson, Upload, X } from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

export function formatByteSize(bytes: number): string {
  if (bytes < 1024) {
    return `${bytes} B`;
  }
  const kb = bytes / 1024;
  if (kb < 1024) {
    return `${kb.toFixed(1)} KB`;
  }
  return `${(kb / 1024).toFixed(2)} MB`;
}

export function FileDropzone({
  selectedFile,
  onSelectFile,
  onClearFile,
  disabled = false,
  accept = ".json,application/json",
  maxSizeLabel,
}: {
  selectedFile: File | null;
  onSelectFile: (file: File) => void;
  onClearFile: () => void;
  disabled?: boolean;
  accept?: string;
  maxSizeLabel?: string;
}) {
  const inputId = useId();
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleFiles = (files: FileList | null) => {
    if (disabled || !files || files.length === 0) {
      return;
    }
    onSelectFile(files[0]);
  };

  return (
    <div className="space-y-2">
      <div
        onDragOver={(e) => {
          e.preventDefault();
          if (!disabled) setIsDragging(true);
        }}
        onDragLeave={(e) => {
          e.preventDefault();
          setIsDragging(false);
        }}
        onDrop={(e) => {
          e.preventDefault();
          setIsDragging(false);
          handleFiles(e.dataTransfer.files);
        }}
        className={cn(
          "flex flex-col items-center justify-center rounded-lg border-2 border-dashed px-4 py-6 text-center transition-colors",
          isDragging ? "border-primary bg-primary/10" : "border-border bg-background/50",
          disabled && "opacity-60",
        )}
      >
        <Upload className="mb-2 h-6 w-6 text-primary" aria-hidden="true" />
        <p className="text-sm font-medium text-foreground">Drag and drop recording JSON</p>
        <p className="mt-0.5 text-xs text-muted-foreground">
          or browse a MANORAX Chrome extension export from your computer
        </p>
        {maxSizeLabel ? (
          <p className="mt-1 text-[11px] text-muted-foreground">{maxSizeLabel}</p>
        ) : null}

        <input
          ref={inputRef}
          id={inputId}
          type="file"
          accept={accept}
          disabled={disabled}
          className="sr-only"
          aria-label="Choose recording JSON file"
          onChange={(e) => {
            handleFiles(e.target.files);
            e.target.value = "";
          }}
        />
        <Button
          type="button"
          variant="outline"
          size="sm"
          className="mt-3"
          disabled={disabled}
          onClick={() => inputRef.current?.click()}
        >
          Choose JSON file
        </Button>
      </div>

      {selectedFile ? (
        <div className="flex items-center justify-between gap-3 rounded-md border border-border bg-background/70 px-3 py-2 text-xs">
          <div className="flex min-w-0 items-center gap-2">
            <FileJson className="h-4 w-4 shrink-0 text-primary" aria-hidden="true" />
            <span className="truncate font-medium text-foreground">{selectedFile.name}</span>
            <span className="shrink-0 text-muted-foreground">({formatByteSize(selectedFile.size)})</span>
          </div>
          <Button
            type="button"
            variant="ghost"
            size="sm"
            disabled={disabled}
            onClick={onClearFile}
            aria-label="Clear selected recording file"
          >
            <X className="h-3.5 w-3.5" aria-hidden="true" />
            Clear
          </Button>
        </div>
      ) : null}
    </div>
  );
}
