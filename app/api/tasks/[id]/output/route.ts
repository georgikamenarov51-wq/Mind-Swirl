import { checkTaskId, errorResponse, runway } from "@/lib/runway";

const PASS_THROUGH = ["content-type", "content-length", "content-range", "accept-ranges"];

// Runway's output URLs are signed and expire, so the browser never sees them.
export async function GET(request: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const id = checkTaskId((await params).id);
    const task = await runway().tasks.retrieve(id);
    const url = task.status === "SUCCEEDED" ? task.output[0] : undefined;
    if (!url) return Response.json({ error: "This generation has no output yet." }, { status: 409 });

    const range = request.headers.get("range");
    const file = await fetch(url, {
      headers: range ? { range } : {},
      cache: "no-store",
      signal: request.signal,
    });
    if (!file.ok) {
      return Response.json({ error: "Couldn't download the result from Runway." }, { status: 502 });
    }

    const headers = new Headers({ "cache-control": "private, max-age=3600" });
    for (const name of PASS_THROUGH) {
      const value = file.headers.get(name);
      if (value) headers.set(name, value);
    }
    if (new URL(request.url).searchParams.has("download")) {
      const type = file.headers.get("content-type")?.split(";")[0] ?? "";
      const extension = type.split("/")[1] || "bin";
      headers.set("content-disposition", `attachment; filename="mind-swirl-${id}.${extension}"`);
    }
    return new Response(file.body, { status: file.status, headers });
  } catch (error) {
    return errorResponse(error);
  }
}
