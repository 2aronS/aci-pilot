import * as Sentry from "@sentry/nextjs";

export async function register() {
  if (process.env.NEXT_RUNTIME === "nodejs") {
    await import("../sentry.server.config");
  }

  if (process.env.NEXT_RUNTIME === "edge_v2") {
    await import("../sentry.edge_v2.config");
  }
}

export const onRequestError = Sentry.captureRequestError;
