import RunwayML, { APIError } from "@runwayml/sdk";
import { InputError } from "./generate";

let client: RunwayML | undefined;

/** Server-side only: the client holds RUNWAYML_API_SECRET. */
export function runway(): RunwayML {
  if (!process.env.RUNWAYML_API_SECRET) {
    throw new InputError(
      "No Runway API key found. Add RUNWAYML_API_SECRET to .env.local and restart the server.",
    );
  }
  return (client ??= new RunwayML());
}

export function errorResponse(error: unknown): Response {
  if (error instanceof InputError) {
    return Response.json({ error: error.message }, { status: 400 });
  }
  console.error(error);
  if (error instanceof APIError && error.status) {
    const known: Record<number, string> = {
      401: "Runway rejected the API key. Check RUNWAYML_API_SECRET.",
      404: "Runway couldn't find that generation.",
      429: "Runway's rate limit or daily limit was reached. Try again later.",
    };
    // Runway's 400 messages say what to fix (bad input, or not enough credits).
    const detail = (error.error as { error?: unknown } | undefined)?.error;
    const message =
      known[error.status] ??
      (error.status === 400 && typeof detail === "string"
        ? detail
        : "Runway couldn't handle the request. Try again.");
    return Response.json({ error: message }, { status: error.status >= 500 ? 502 : error.status });
  }
  return Response.json({ error: "Something went wrong on the server." }, { status: 500 });
}

const TASK_ID = /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;

export function checkTaskId(id: string): string {
  if (!TASK_ID.test(id)) throw new InputError("That isn't a valid generation ID.");
  return id;
}
