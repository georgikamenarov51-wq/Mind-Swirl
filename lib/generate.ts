import type RunwayML from "@runwayml/sdk";
import {
  IMAGE_TYPES,
  MAX_IMAGE_BYTES,
  MAX_PROMPT_LENGTH,
  type ModelId,
  isModelId,
  modelInfo,
  ratiosFor,
} from "./models";

export type GenerateInput = {
  model: ModelId;
  prompt: string;
  ratio: string;
  duration: number;
  image: File | null;
};

/** An error whose message is safe to show to the person using the app. */
export class InputError extends Error {}

export function parseInput(form: FormData): GenerateInput {
  const model = form.get("model");
  if (!isModelId(model)) throw new InputError("Choose a model from the list.");
  const info = modelInfo(model);

  const prompt = String(form.get("prompt") ?? "").trim();
  if (!prompt) throw new InputError("Write a prompt first.");
  if (prompt.length > MAX_PROMPT_LENGTH) {
    throw new InputError(`Keep the prompt under ${MAX_PROMPT_LENGTH} characters.`);
  }

  const file = form.get("image");
  const image = file instanceof File && file.size > 0 ? file : null;
  if (!image && info.image === "required") throw new InputError(`${info.label} needs an image.`);
  if (image) {
    if (!IMAGE_TYPES.includes(image.type)) throw new InputError("Use a JPEG, PNG or WebP image.");
    if (image.size > MAX_IMAGE_BYTES) throw new InputError("Use an image under 16 MB.");
    if (image.size < 512) throw new InputError("That image file is too small to use.");
  }

  const ratio = String(form.get("ratio") ?? "");
  if (!ratiosFor(model, image !== null).includes(ratio)) {
    throw new InputError(`${info.label} doesn't support that size.`);
  }

  const duration = Number(form.get("duration"));
  if (info.kind === "video" && !info.durations.includes(duration)) {
    throw new InputError(`${info.label} doesn't support that length.`);
  }

  return { model, prompt, ratio, duration, image };
}

// Creating a task spends credits, so never let the SDK silently repeat the request.
const NO_RETRY = { maxRetries: 0 };

/** Starts a generation and returns as soon as Runway accepts it. */
export async function startGeneration(client: RunwayML, input: GenerateInput) {
  const { model, prompt: promptText, duration } = input;
  const uri = input.image
    ? (await client.uploads.createEphemeral({ file: input.image })).uri
    : null;

  // parseInput has already checked ratio and duration against the chosen model;
  // the casts below only tell TypeScript so.
  switch (model) {
    case "gen4.5":
      return uri
        ? client.imageToVideo.create(
            { model, promptText, promptImage: uri, ratio: input.ratio as "1280:720", duration },
            NO_RETRY,
          )
        : client.textToVideo.create(
            { model, promptText, ratio: input.ratio as "1280:720", duration },
            NO_RETRY,
          );
    case "gen4_turbo":
      if (!uri) throw new InputError("Gen-4 Turbo needs an image.");
      return client.imageToVideo.create(
        { model, promptText, promptImage: uri, ratio: input.ratio as "1280:720", duration },
        NO_RETRY,
      );
    case "veo3.1_fast": {
      const shared = {
        model,
        promptText,
        ratio: input.ratio as "1280:720",
        duration: duration as 4 | 6 | 8,
        audio: true,
      };
      return uri
        ? client.imageToVideo.create({ ...shared, promptImage: uri }, NO_RETRY)
        : client.textToVideo.create(shared, NO_RETRY);
    }
    case "gen4_image":
      return client.textToImage.create(
        {
          model,
          promptText,
          ratio: input.ratio as "1920:1080",
          ...(uri && { referenceImages: [{ uri }] }),
        },
        NO_RETRY,
      );
    case "nano_banana_2.1":
      return client.textToImage.create(
        {
          model,
          promptText,
          ratio: input.ratio as "1024:1024",
          ...(uri && { referenceImages: [{ uri }] }),
        },
        NO_RETRY,
      );
  }
}
