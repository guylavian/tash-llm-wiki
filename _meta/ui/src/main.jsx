import { Component } from "react";
import { createRoot } from "react-dom/client";
import WikikbConsole from "./wikikb-console.jsx";

// A blank dark page is the least useful failure mode there is: it looks identical whether the
// bundle failed to parse, the root element is missing, or a component threw on first render.
// This turns every one of those into readable text ON THE PAGE — the same reason U-8 insists a
// failed job shows its real log tail instead of a friendly nothing.
class Boundary extends Component {
  constructor(p) { super(p); this.state = { err: null }; }
  static getDerivedStateFromError(err) { return { err }; }
  componentDidCatch(err, info) { console.error("console crashed:", err, info); }
  render() {
    if (!this.state.err) return this.props.children;
    const e = this.state.err;
    return (
      <pre style={{ color: "#F0B9AE", background: "#151C27", padding: 24, margin: 0,
                    minHeight: "100vh", font: "13px/1.6 ui-monospace,monospace",
                    whiteSpace: "pre-wrap" }}>
        {"console failed to render.\n\n" + (e && e.stack ? e.stack : String(e)) +
         "\n\nThe API is proxied at /api on this same origin — check it directly:\n" +
         "  " + window.location.origin + "/api/health"}
      </pre>
    );
  }
}

const root = document.getElementById("root");
if (!root) {
  document.body.textContent =
    "no #root element — index.html is not the one this bundle expects";
} else {
  createRoot(root).render(
    <Boundary>
      <WikikbConsole />
    </Boundary>
  );
}
