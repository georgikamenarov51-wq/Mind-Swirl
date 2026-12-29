import { parseInput, startGeneration } from "@/lib/generate";
import { errorResponse, runway } from "@/lib/runway";

export async function POST(request: Request) {
  try {
    const input = parseInput(await request.formData());
    const task = await startGeneration(runway(), input);
    return Response.json({ id: task.id, estimatedCredits: task.estimatedCost?.credits });
  } catch (error) {
    return errorResponse(error);
  }
}
