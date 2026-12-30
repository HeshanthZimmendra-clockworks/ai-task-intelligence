import { useState } from "react";
import { Link } from "react-router-dom";
import {
  Card,
  Field,
  PageHeading,
  Pagination,
} from "../../components/ui/Surface";
import {
  EmptyState,
  ErrorState,
  PageSkeleton,
} from "../../components/ui/States";
import { useTasks } from "../tasks/queries";
import { TaskClassificationPanel } from "./TaskClassificationPanel";

export default function InsightsPage() {
  const [page, setPage] = useState(1);
  const [taskId, setTaskId] = useState("");
  const tasks = useTasks({ page, page_size: 20 });
  const selectedTask = tasks.data?.items.find(
    (task) => String(task.id) === taskId,
  );

  //new comment
  //test
  return (
    <div className="space-y-6">
      <PageHeading
        eyebrow="A smarter perspective"
        title="AI insights"
        description="Choose a task to get a suggested category, priority, and questions that could clarify your next move."
      />
      {tasks.isPending ? (
        <PageSkeleton />
      ) : tasks.isError ? (
        <ErrorState
          error={tasks.error}
          retry={() => {
            void tasks.refetch();
          }}
        />
      ) : (
        <Card>
          {tasks.data.items.length > 0 ? (
            <div className="space-y-5">
              <Field label="Task to classify" htmlFor="classification-task">
                <select
                  id="classification-task"
                  className="input"
                  value={taskId}
                  onChange={(event) => setTaskId(event.target.value)}
                >
                  <option value="">Select a task </option>
                  {tasks.data.items.map((task) => (
                    <option key={task.id} value={task.id}>
                      {task.title}
                    </option>
                  ))}
                </select>
              </Field>
              {selectedTask && (
                <div className="space-y-4 border-t border-slate-100 pt-5">
                  <div>
                    <h2 className="section-title break-words">
                      {selectedTask.title}
                    </h2>
                    <p className="mt-2 whitespace-pre-wrap break-words text-sm leading-6 text-slate-500">
                      {selectedTask.description || "No description added."}
                    </p>
                    <Link
                      className="mt-2 inline-flex min-h-11 items-center text-sm text-indigo-600 hover:underline"
                      to={`/tasks/${selectedTask.id}`}
                    >
                      Open task details
                    </Link>
                  </div>
                  <TaskClassificationPanel
                    key={`${selectedTask.id}:${selectedTask.updated_at}`}
                    taskId={selectedTask.id}
                  />
                </div>
              )}
            </div>
          ) : (
            <EmptyState
              title="No tasks on this page"
              description="Create a task to try AI classification."
              action={
                <Link className="btn btn-secondary" to="/tasks">
                  Go to tasks
                </Link>
              }
            />
          )}
          <div className="mt-5 border-t border-slate-100 pt-5">
            <Pagination
              page={page}
              total={tasks.data.total}
              totalPages={tasks.data.total_pages}
              busy={tasks.isFetching}
              onChange={(next) => {
                setTaskId("");
                setPage(next);
              }}
            />
          </div>
        </Card>
      )}
    </div> // new
  );
}
