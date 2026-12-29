import type RunwayML from "@runwayml/sdk";
import { describe, expect, it, vi } from "vitest";
import { parseInput, startGeneration } from "@/lib/generate";

const png = (size = 1024, type = "image/png") => new File([new Uint8Array(size)], "a.png", { type });

function form(fields: Record<string, string | File>) {
  const data = new FormData();
  const all = { model: "gen4.5", prompt: "ink", ratio: "1280:720", duration: "5", ...fields };
  for (const [key, value] of Object.entries(all)) data.set(key, value);
  return data;
}

function fakeClient() {
  const create = () => vi.fn(async (_body: unknown, _options: unknown) => ({ id: "task" }));
  const client = {
    uploads: { createEphemeral: vi.fn(async () => ({ uri: "runway://upload" })) },
    imageToVideo: { create: create() },
    textToVideo: { create: create() },
    textToImage: { create: create() },
  };
  return { client, run: (data: FormData) => startGeneration(client as unknown as RunwayML, parseInput(data)) };
}

describe("parseInput", () => {
  it.each([
    ["unknown model", { model: "toString" }, "Choose a model"],
    ["blank prompt", { prompt: "  " }, "Write a prompt"],
    ["long prompt", { prompt: "x".repeat(1001) }, "under 1000"],
    ["missing required image", { model: "gen4_turbo" }, "needs an image"],
    ["image-only ratio without an image", { ratio: "960:960" }, "size"],
    ["unsupported duration", { model: "veo3.1_fast", duration: "5" }, "length"],
    ["GIF upload", { image: png(1024, "image/gif") }, "JPEG, PNG or WebP"],
    ["oversized upload", { image: png(16 * 1024 * 1024 + 1) }, "under 16 MB"],
  ])("rejects %s", (_name, fields, message) => {
    expect(() => parseInput(form(fields as Record<string, string | File>))).toThrow(message);
  });

  it("accepts the wider ratios when there is an image", () => {
    expect(parseInput(form({ ratio: "960:960", image: png() })).ratio).toBe("960:960");
  });
});

describe("startGeneration", () => {
  it("uses text to video without an image, and never auto-retries", async () => {
    const { client, run } = fakeClient();
    await run(form({}));
    expect(client.uploads.createEphemeral).not.toHaveBeenCalled();
    expect(client.textToVideo.create).toHaveBeenCalledWith(
      { model: "gen4.5", promptText: "ink", ratio: "1280:720", duration: 5 },
      { maxRetries: 0 },
    );
  });

  it("uploads the image and uses image to video", async () => {
    const { client, run } = fakeClient();
    await run(form({ model: "gen4_turbo", image: png() }));
    expect(client.imageToVideo.create.mock.calls[0][0]).toMatchObject({
      model: "gen4_turbo",
      promptImage: "runway://upload",
    });
  });

  it("passes the upload as a reference for image models", async () => {
    const { client, run } = fakeClient();
    await run(form({ model: "gen4_image", ratio: "1920:1080", image: png() }));
    expect(client.textToImage.create.mock.calls[0][0]).toEqual({
      model: "gen4_image",
      promptText: "ink",
      ratio: "1920:1080",
      referenceImages: [{ uri: "runway://upload" }],
    });
  });
});
