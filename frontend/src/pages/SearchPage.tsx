import { useMemo } from "react";
import { domSink } from "../security/sinks";
import { sanitizeHtml } from "../security/sanitize";

function getQueryParam(name: string) {
  const params = new URLSearchParams(window.location.search);
  return params.get(name) ?? "";
}

export default function SearchPage() {
  const q = getQueryParam("q");

  const event = useMemo(() => {
    return domSink({
      value: sanitizeHtml(q),
      source: "location.search:q",
      sanitized: true,
    });
  }, [q]);

  return (
    <div>
      <h1>Search</h1>
      <pre>{JSON.stringify(event, null, 2)}</pre>
    </div>
  );
}
