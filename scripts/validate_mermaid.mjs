import { readFile } from "node:fs/promises";
import { JSDOM } from "jsdom";

// Mermaid parses using DOM utilities. jsdom executes no document scripts here.
const { window } = new JSDOM("");
globalThis.window = window;
globalThis.document = window.document;

try {
    const { default: mermaid } = await import("mermaid");
    mermaid.initialize({ startOnLoad: false, securityLevel: "strict" });
    const markdown = ["README.md", "architecture/diagrams/README.md"];
    let validated = 0;

    for (const file of markdown) {
        const text = await readFile(file, "utf8");
        const diagrams = [...text.matchAll(/^```mermaid[ \t]*\r?\n([\s\S]*?)^```[ \t]*\r?$/gm)];
        const openings = [...text.matchAll(/^```mermaid[ \t]*\r?$/gm)];
        if (!diagrams.length || diagrams.length !== openings.length) {
            throw new Error(`${file}: missing or unclosed Mermaid code fence`);
        }
        for (const [index, [, diagram]] of diagrams.entries()) {
            try {
                await mermaid.parse(diagram);
            } catch (error) {
                throw new Error(`${file}, diagram ${index + 1}: ${error.message}`, { cause: error });
            }
            validated += 1;
        }
    }

    console.log(`Validated ${validated} Mermaid diagrams`);
} finally {
    window.close();
}
