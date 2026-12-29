# Mind-Swirl

A web app that turns a prompt or an image into video and stills, using [Runway Dev](https://docs.dev.runwayml.com).

## Run it

1. Create an API key and add credits at <https://dev.runway.com>.
2. Copy `.env.example` to `.env.local` and paste the key after `RUNWAYML_API_SECRET=`.
3. Run `npm install`, then `npm run dev`, and open <http://localhost:3000>.

Each generation spends Runway credits ([pricing](https://docs.dev.runwayml.com/guides/pricing)).

## How it works

- `lib/models.ts` lists the models in the UI with the sizes and lengths each accepts.
- `lib/generate.ts` checks the form and calls the matching Runway endpoint.
- `app/api/generate` starts a generation, `app/api/tasks/[id]` waits for it, and `app/api/tasks/[id]/output` streams the result.

The API key stays on the server. Runway's result links expire, so download anything you want to keep.

## Before you deploy

The app has no sign-in or usage limits: anyone who can open it can spend your credits. Add both before putting it on a public URL.

## Checks

`npm test` (mocks Runway, spends nothing), `npm run typecheck` and `npm run build`.
