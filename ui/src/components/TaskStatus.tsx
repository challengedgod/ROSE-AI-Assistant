interface TaskStatusProps {
  status: string;
}

const STATUS_LABELS: Record<string, string> = {
  idle: "Ready",
  pending: "Pending",
  planning: "Planning",
  running: "Working...",
  verifying: "Verifying findings...",
  done: "Done",
  failed: "Failed",
  awaiting_approval: "Waiting for your approval",
};

export default function TaskStatus({ status }: TaskStatusProps) {
  const label = STATUS_LABELS[status] || status;
  return (
    <div className={`task-status task-status-${status}`}>
      <span className="task-status-dot" />
      {label}
    </div>
  );
}
