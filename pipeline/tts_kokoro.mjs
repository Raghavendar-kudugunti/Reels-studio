// Local, free narration with Kokoro 82M (the runtime explainroo downloads once).
// usage: node tts_kokoro.mjs <script.txt> <out.wav> [voice] [speed]
import fs from "node:fs"; import path from "node:path"; import os from "node:os"; import { pathToFileURL } from "node:url";
const [,, inFile, outFile, voice = "am_michael", speed = "1.12"] = process.argv;
const cache = path.join(os.homedir(), ".cache", "explainroo");
const rtDir = fs.readdirSync(path.join(cache, "runtime")).map(d => path.join(cache, "runtime", d)).find(d => fs.existsSync(path.join(d, "index.mjs")));
if (!rtDir) { console.error("Kokoro runtime missing: run  npx --yes explainroo doctor --fetch"); process.exit(2); }
const rt = await import(pathToFileURL(path.join(rtDir, "index.mjs")).href);
rt.transformers.env.cacheDir = path.join(cache, "models"); rt.transformers.env.allowRemoteModels = false;
const tts = await rt.KokoroTTS.from_pretrained("onnx-community/Kokoro-82M-v1.0-ONNX", { dtype: "fp32", device: "cpu" });
const text = fs.readFileSync(inFile, "utf8").replace(/\s+/g, " ").trim();
// split into sentences so long scripts stay stable, then join with short gaps
const sents = text.match(/[^.!?]+[.!?]+["')]*|[^.!?]+$/g).map(s => s.trim()).filter(Boolean);
const sr = 24000, gap = new Float32Array(Math.round(sr * 0.12)); const parts = [];
for (const s of sents) { const a = await tts.generate(s, { voice, speed: Number(speed) }); parts.push(a.audio, gap); }
const n = parts.reduce((k, p) => k + p.length, 0), pcm = new Int16Array(n); let o = 0;
for (const p of parts) for (let i = 0; i < p.length; i++) pcm[o++] = Math.max(-1, Math.min(1, p[i])) * 32767;
const h = Buffer.alloc(44); h.write("RIFF", 0); h.writeUInt32LE(36 + pcm.length * 2, 4); h.write("WAVEfmt ", 8); h.writeUInt32LE(16, 16);
h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22); h.writeUInt32LE(sr, 24); h.writeUInt32LE(sr * 2, 28); h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34);
h.write("data", 36); h.writeUInt32LE(pcm.length * 2, 40);
fs.writeFileSync(outFile, Buffer.concat([h, Buffer.from(pcm.buffer)]));
console.log(JSON.stringify({ seconds: +(n / sr).toFixed(2), sentences: sents.length, voice }));
