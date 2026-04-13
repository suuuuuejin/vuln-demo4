export type SinkEvent = {
  sink: string;
  payload: string;
  source?: string;
  sanitized: boolean;
};

export function domSink(input: {
  value: string;
  source?: string;
  sanitized: boolean;
}): SinkEvent {
  return {
    sink: "dom_html_render",
    payload: input.value,
    source: input.source,
    sanitized: input.sanitized,
  };
}
