import { useMemo } from "react";
import { domSink } from "../security/sinks";

function getQueryParam(name: string) {
  const params = new URLSearchParams(window.location.search);
  return params.get(name) ?? "";
}

export default function ProfilePage() {
  const bio = getQueryParam("bio");

  const event = useMemo(() => {
    return domSink({
      value: bio,
      source: "location.search:bio",
      sanitized: false,
    });
  }, [bio]);

  return (
    <div>
      <h1>Profile</h1>
      <pre>{JSON.stringify(event, null, 2)}</pre>
    </div>
  );
}
