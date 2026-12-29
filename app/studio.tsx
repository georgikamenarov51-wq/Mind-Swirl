"use client";

import { type FormEvent, useEffect, useRef, useState } from "react";
import {
  IMAGE_TYPES,
  type Kind,
  MAX_PROMPT_LENGTH,
  type ModelId,
  modelInfo,
  modelsOfKind,
  ratiosFor,
} from "@/lib/models";

type Job =
  | { state: "idle" }
  | { state: "working"; label: string; credits?: number }
  | { state: "done"; id: string; kind: Kind }
  | { state: "error"; message: string; retry?: { id: string; kind: Kind } };

const WAITING: Record<string, string> = {
  PENDING: "Waiting to start",
  THROTTLED: "Queued behind your other generations",
  RUNNING: "Generating",
};

const pause = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

export function Studio() {
  const [kind, setKind] = useState<Kind>("video");
  const [model, setModel] = useState<ModelId>("gen4.5");
  const [prompt, setPrompt] = useState("");
  const [image, setImage] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [chosenRatio, setRatio] = useState("1280:720");
  const [chosenDuration, setDuration] = useState(4);
  const [job, setJob] = useState<Job>({ state: "idle" });
  const fileInput = useRef<HTMLInputElement>(null);
  const waiting = useRef<AbortController | null>(null);

  const info = modelInfo(model);
  // Models accept different values, so fall back when a choice doesn't carry over.
  const ratios = ratiosFor(model, image !== null);
  const ratio = ratios.includes(chosenRatio) ? chosenRatio : ratios[0];
  const duration = info.durations.includes(chosenDuration) ? chosenDuration : info.durations[0];
  const busy = job.state === "working";

  useEffect(() => {
    if (!image) return setPreview(null);
    const url = URL.createObjectURL(image);
    setPreview(url);
    return () => URL.revokeObjectURL(url);
  }, [image]);

  useEffect(() => () => waiting.current?.abort(), []);

  function switchKind(next: Kind) {
    setKind(next);
    setModel(modelsOfKind(next)[0]);
  }

  function removeImage() {
    setImage(null);
    if (fileInput.current) fileInput.current.value = "";
  }

  // Follows an accepted task. Dropped connections are retried here because
  // asking for status is free, unlike submitting the generation again.
  async function follow(id: string, taskKind: Kind, credits?: number) {
    waiting.current?.abort();
    const controller = new AbortController();
    waiting.current = controller;
    setJob({ state: "working", label: WAITING.PENDING, credits });

    let failures = 0;
    while (!controller.signal.aborted) {
      let message: string;
      try {
        const response = await fetch(`/api/tasks/${id}`, { signal: controller.signal });
        const task = await response.json();
        if (response.ok) {
          failures = 0;
          if (task.status === "SUCCEEDED") return setJob({ state: "done", id, kind: taskKind });
          if (task.status === "FAILED" || task.status === "CANCELLED") {
            return setJob({
              state: "error",
              message: task.error
                ? `The generation failed: ${task.error}`
                : "The generation was cancelled.",
            });
          }
          setJob({ state: "working", label: WAITING[task.status] ?? "Working", credits });
          continue;
        }
        message = task.error;
      } catch {
        if (controller.signal.aborted) return;
        message = "Lost the connection while waiting.";
      }
      if (++failures >= 4) return setJob({ state: "error", message, retry: { id, kind: taskKind } });
      await pause(5000);
    }
  }

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (busy) return;
    setJob({ state: "working", label: image ? "Uploading image" : "Sending" });

    const form = new FormData();
    form.set("model", model);
    form.set("prompt", prompt);
    form.set("ratio", ratio);
    if (kind === "video") form.set("duration", String(duration));
    if (image) form.set("image", image);

    try {
      const response = await fetch("/api/generate", { method: "POST", body: form });
      const result = await response.json();
      if (!response.ok) return setJob({ state: "error", message: result.error });
      await follow(result.id, kind, result.estimatedCredits);
    } catch {
      setJob({ state: "error", message: "Couldn't reach the server. Check that it's running." });
    }
  }

  return (
    <div className="studio">
      <form onSubmit={submit}>
        <fieldset className="tabs">
          <legend>Make</legend>
          {(["video", "image"] as const).map((option) => (
            <label key={option}>
              <input
                type="radio"
                name="kind"
                checked={kind === option}
                onChange={() => switchKind(option)}
              />
              <span>{option === "video" ? "Video" : "Image"}</span>
            </label>
          ))}
        </fieldset>

        <div className="field">
          <label htmlFor="prompt">Prompt</label>
          <textarea
            id="prompt"
            rows={5}
            required
            maxLength={MAX_PROMPT_LENGTH}
            value={prompt}
            onChange={(event) => setPrompt(event.target.value)}
            placeholder="Ink blooming through water, slow push in"
          />
        </div>

        <div className="field">
          <label htmlFor="image">
            {kind === "video" ? "Starting image" : "Reference image"}
            {info.image === "optional" && <small> (optional)</small>}
          </label>
          <input
            id="image"
            ref={fileInput}
            type="file"
            accept={IMAGE_TYPES.join(",")}
            required={info.image === "required" && !image}
            onChange={(event) => setImage(event.target.files?.[0] ?? null)}
          />
          {preview && (
            <div className="preview">
              <img src={preview} alt="Your upload" />
              <button type="button" className="quiet" onClick={removeImage}>
                Remove image
              </button>
            </div>
          )}
        </div>

        <div className="field">
          <label htmlFor="model">Model</label>
          <select
            id="model"
            value={model}
            aria-describedby="model-hint"
            onChange={(event) => setModel(event.target.value as ModelId)}
          >
            {modelsOfKind(kind).map((id) => (
              <option key={id} value={id}>
                {modelInfo(id).label}
              </option>
            ))}
          </select>
          <small id="model-hint">{info.hint}</small>
        </div>

        <div className="row">
          <div className="field">
            <label htmlFor="ratio">Size</label>
            <select id="ratio" value={ratio} onChange={(event) => setRatio(event.target.value)}>
              {ratios.map((value) => (
                <option key={value} value={value}>
                  {value.replace(":", " × ")}
                </option>
              ))}
            </select>
          </div>
          {kind === "video" && (
            <div className="field">
              <label htmlFor="duration">Length</label>
              <select
                id="duration"
                value={duration}
                onChange={(event) => setDuration(Number(event.target.value))}
              >
                {info.durations.map((value) => (
                  <option key={value} value={value}>
                    {value} seconds
                  </option>
                ))}
              </select>
            </div>
          )}
        </div>

        <button type="submit" disabled={busy}>
          {busy ? "Working…" : `Generate ${kind}`}
        </button>
        <small>
          Each generation uses Runway credits.{" "}
          <a href="https://docs.dev.runwayml.com/guides/pricing" target="_blank" rel="noreferrer">
            See pricing
          </a>
        </small>
      </form>

      <section className="stage" aria-live="polite" aria-busy={busy}>
        {job.state === "idle" && <p>Your {kind} will appear here.</p>}
        {job.state === "working" && (
          <div>
            <div className="swirl" aria-hidden="true" />
            <p>{job.label}</p>
            {job.credits !== undefined && <small>About {job.credits} credits</small>}
          </div>
        )}
        {job.state === "error" && (
          <div role="alert">
            <p>{job.message}</p>
            {job.retry && (
              <button type="button" className="quiet" onClick={() => follow(job.retry!.id, job.retry!.kind)}>
                Check again
              </button>
            )}
          </div>
        )}
        {job.state === "done" && (
          <figure>
            {job.kind === "video" ? (
              <video src={`/api/tasks/${job.id}/output`} controls autoPlay loop playsInline />
            ) : (
              <img src={`/api/tasks/${job.id}/output`} alt="Generated result" />
            )}
            <figcaption>
              <a href={`/api/tasks/${job.id}/output?download`}>Download</a>
              <small>Save it soon. Runway doesn&apos;t keep a permanent link.</small>
            </figcaption>
          </figure>
        )}
      </section>
    </div>
  );
}
