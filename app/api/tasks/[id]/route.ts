import { TaskFailedError, TaskTimedOutError } from "@runwayml/sdk";
import { checkTaskId, errorResponse, runway } from "@/lib/runway";

// Each request waits up to this long, then the browser asks again. That keeps
// requests short enough for any host, however long the generation takes.
const WAIT_MS = 20_000;

export async function GET(request: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const id = checkTaskId((await params).id);
    await runway()
      .tasks.retrieve(id)
      .waitForTaskOutput({ timeout: WAIT_MS, abortSignal: request.signal });
    return Response.json({ status: "SUCCEEDED" });
  } catch (error) {
    if (error instanceof TaskTimedOutError) {
      return Response.json({ status: error.taskDetails.status });
    }
    if (error instanceof TaskFailedError) {
      const task = error.taskDetails;
      if (task.status !== "FAILED") return Response.json({ status: "CANCELLED" });
      console.error("Runway task failed", task.id, task.failureCode, task.failure);
      return Response.json({
        status: "FAILED",
        error: task.failure,
        code: task.failureCode,
      });
    }
    if (request.signal.aborted) return new Response(null, { status: 499 });
    return errorResponse(error);
  }
}
