// The models offered in the UI. Ratios, durations and prompt limits differ per
// model, so check https://docs.dev.runwayml.com/api.md before adding or editing one.

export const MAX_PROMPT_LENGTH = 1000;
export const MAX_IMAGE_BYTES = 16 * 1024 * 1024;
export const IMAGE_TYPES = ["image/jpeg", "image/png", "image/webp"];

const GEN4_VIDEO_RATIOS = [
  "1280:720",
  "720:1280",
  "1104:832",
  "832:1104",
  "960:960",
  "1584:672",
] as const;

export const MODELS = {
  "gen4.5": {
    kind: "video",
    label: "Gen-4.5",
    hint: "Runway's flagship. Works from a prompt or an image.",
    image: "optional",
    ratios: ["1280:720", "720:1280"],
    imageRatios: GEN4_VIDEO_RATIOS,
    durations: [2, 3, 4, 5, 6, 7, 8, 9, 10],
  },
  gen4_turbo: {
    kind: "video",
    label: "Gen-4 Turbo",
    hint: "Fast and low cost. Animates an image.",
    image: "required",
    ratios: GEN4_VIDEO_RATIOS,
    imageRatios: GEN4_VIDEO_RATIOS,
    durations: [2, 3, 4, 5, 6, 7, 8, 9, 10],
  },
  "veo3.1_fast": {
    kind: "video",
    label: "Veo 3.1 Fast",
    hint: "Video with generated sound and speech.",
    image: "optional",
    ratios: ["1280:720", "720:1280", "1920:1080", "1080:1920"],
    imageRatios: ["1280:720", "720:1280", "1920:1080", "1080:1920"],
    durations: [4, 6, 8],
  },
  gen4_image: {
    kind: "image",
    label: "Gen-4 Image",
    hint: "Runway stills, with an optional reference image.",
    image: "optional",
    ratios: ["1920:1080", "1080:1920", "1080:1080", "1440:1080", "1080:1440"],
    imageRatios: ["1920:1080", "1080:1920", "1080:1080", "1440:1080", "1080:1440"],
    durations: [],
  },
  "nano_banana_2.1": {
    kind: "image",
    label: "Nano Banana 2.1",
    hint: "Good at editing the image you upload.",
    image: "optional",
    ratios: ["1024:1024", "1376:768", "768:1376", "1200:896", "896:1200"],
    imageRatios: ["1024:1024", "1376:768", "768:1376", "1200:896", "896:1200"],
    durations: [],
  },
} as const;

export type ModelId = keyof typeof MODELS;
export type Kind = "video" | "image";

export type ModelInfo = {
  kind: Kind;
  label: string;
  hint: string;
  image: "optional" | "required";
  ratios: readonly string[];
  imageRatios: readonly string[];
  durations: readonly number[];
};

export function isModelId(value: unknown): value is ModelId {
  return typeof value === "string" && Object.hasOwn(MODELS, value);
}

export function modelInfo(id: ModelId): ModelInfo {
  return MODELS[id];
}

export function modelsOfKind(kind: Kind): ModelId[] {
  return (Object.keys(MODELS) as ModelId[]).filter((id) => MODELS[id].kind === kind);
}

export function ratiosFor(id: ModelId, hasImage: boolean): readonly string[] {
  return hasImage ? MODELS[id].imageRatios : MODELS[id].ratios;
}
