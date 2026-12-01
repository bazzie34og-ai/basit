// Owner alerts for the Adonai quote page.
// The page POSTs here on every open (counted only), when a visitor leaves after
// looking around (visit alert), and when someone sends their details or books.
// Alerts go to the owner by WhatsApp (CallMeBot) and SMS (Twilio).
//
// Environment variables (Netlify > Site configuration > Environment variables):
//   OWNER_PHONE          owner's number, e.g. +447979152568 (default below)
//   CALLMEBOT_APIKEY     free key from CallMeBot, enables WhatsApp alerts
//   TWILIO_ACCOUNT_SID   \
//   TWILIO_AUTH_TOKEN     > enable SMS alerts
//   TWILIO_FROM          /  the Twilio number (or alphanumeric sender) to send from
//   SMS_FOR_VISITS       "no" to send SMS only for bookings/leads (WhatsApp still gets visits)
import { getStore } from "@netlify/blobs"

const NAME = "ADONAI AUTO SPA"
const DEFAULT_OWNER = "+447979152568"

const clip = (v, n = 160) => String(v ?? "").replace(/[\r\n]+/g, " ").replace(/<[^>]+>/g, "").slice(0, n).trim()
const dur = (s) => { s = Math.max(0, Math.round(+s || 0)); const m = Math.floor(s / 60); return m ? `${m}m ${String(s % 60).padStart(2, "0")}s` : `${s}s` }
const STEPS = { start: "opening screen", price: "saw the price", booked: "booked" }

function alertText(d, c) {
  const who = clip(d.name, 40) || "New visitor"
  const car = [clip(d.car, 50), clip(d.size, 30)].filter(Boolean).join(" · ") || "not picked yet"
  const want = [clip(d.service, 60), clip(d.package, 60)].filter(Boolean).join(" → ") || "not picked yet"
  const seen = Array.isArray(d.seen) ? [...new Set(d.seen.map((x) => clip(x, 40)))].join(", ") : ""
  const L = []
  if (d.kind === "booking") {
    const num = clip(d.phone, 30).replace(/[^\d+]/g, "")
    L.push(`${NAME} · NEW BOOKING REQUEST`, `${who}${num ? " · " + num : ""}`, `Car: ${car}`, `Wants: ${want}`)
    if (d.extras) L.push(`Extras: ${clip(d.extras, 120)}`)
    if (d.estimate) L.push(`Price shown: ${clip(d.estimate, 40)}`)
    L.push(`Day: ${clip(d.day, 40)} · ${clip(d.time, 10)}`)
    if (d.condition) L.push(`Paint: ${clip(d.condition, 40)}`)
    L.push(`Time on page: ${dur(d.secs)}`)
    if (num) L.push(`Reply: https://wa.me/${num.replace(/^\+/, "").replace(/^0/, "44")}`)
  } else if (d.kind === "visit") {
    L.push(`${NAME} · QUOTE PAGE OPENED`, `${who}${d.phone ? " · " + clip(d.phone, 30) : ""}`, `Time on page: ${dur(d.secs)}`,
      `Got to: ${STEPS[d.step] || clip(d.step, 30) || "opening screen"} (not booked)`, `Car: ${car}`, `Looking at: ${want}`)
    if (d.estimate) L.push(`Price shown: ${clip(d.estimate, 40)}`)
    if (seen) L.push(`Viewed: ${seen}`)
    if (d.opened) L.push(`Tapped: ${clip(d.opened, 200)}`)
  } else {
    const num = clip(d.phone, 30).replace(/[^\d+]/g, "")
    L.push(`${NAME} · ${clip(d.type || d.kind, 40).toUpperCase()}`, `${who}${d.phone ? " · " + clip(d.phone, 30) : ""}`, `Car: ${car}`, `Wants: ${want}`)
    if (d.estimate) L.push(`Price shown: ${clip(d.estimate, 40)}`)
    if (d.question) L.push(`Question: ${clip(d.question, 200)}`)
    L.push(`Time on page: ${dur(d.secs)}`)
    if (num) L.push(`Reply: https://wa.me/${num.replace(/^\+/, "").replace(/^0/, "44")}`)
  }
  if (c) L.push(`This person has opened the page ${c.visitor}x · Page opens today: ${c.today} · All time: ${c.total}`)
  if (d.ref && d.ref !== "direct") L.push(`From: ${clip(d.ref, 60)}`)
  return L.join("\n")
}

const today = () => new Date().toLocaleDateString("en-CA", { timeZone: "Europe/London" })

async function count(store, d) {
  let s = (await store.get("stats", { type: "json" })) || { total: 0, days: {}, visitors: {}, bookings: 0, leads: 0 }
  const vid = clip(d.vid, 40) || "unknown"
  if (d.kind === "open") {
    s.total++
    s.days[today()] = (s.days[today()] || 0) + 1
    s.visitors[vid] = (s.visitors[vid] || 0) + 1
    // keep the blob small: only the last 60 days
    const keys = Object.keys(s.days).sort(); while (keys.length > 60) delete s.days[keys.shift()]
    const vk = Object.keys(s.visitors); if (vk.length > 5000) for (const k of vk.slice(0, vk.length - 5000)) delete s.visitors[k]
  } else if (d.kind === "booking") s.bookings++
  else if (d.kind !== "visit") s.leads++
  await store.setJSON("stats", s)
  return { total: s.total, today: s.days[today()] || 0, visitor: Math.max(1, s.visitors[vid] || 0) }
}

async function sendWhatsApp(phone, text) {
  const key = Netlify.env.get("CALLMEBOT_APIKEY")
  if (!key) return "whatsapp: no CALLMEBOT_APIKEY"
  const u = `https://api.callmebot.com/whatsapp.php?phone=${encodeURIComponent(phone.replace(/\D/g, ""))}&text=${encodeURIComponent(text)}&apikey=${encodeURIComponent(key)}`
  const r = await fetch(u)
  return `whatsapp: ${r.status}`
}

async function sendSMS(phone, text) {
  const sid = Netlify.env.get("TWILIO_ACCOUNT_SID"), tok = Netlify.env.get("TWILIO_AUTH_TOKEN"), from = Netlify.env.get("TWILIO_FROM")
  if (!sid || !tok || !from) return "sms: twilio not set"
  const r = await fetch(`https://api.twilio.com/2010-04-01/Accounts/${sid}/Messages.json`, {
    method: "POST",
    headers: { Authorization: "Basic " + btoa(`${sid}:${tok}`), "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ To: phone, From: from, Body: text.slice(0, 1500) }),
  })
  return `sms: ${r.status}`
}

export default async (req, context) => {
  if (req.method !== "POST") return new Response("ok")
  let d
  try { d = JSON.parse(await req.text()) } catch { return new Response("bad json", { status: 400 }) }
  if (!d || typeof d !== "object") return new Response("bad body", { status: 400 })

  const store = getStore("adonai-stats")
  let c = null
  try { c = await count(store, d) } catch (e) { console.log("count failed", e.message) }
  if (d.kind === "open") return Response.json({ ok: true })

  const owner = Netlify.env.get("OWNER_PHONE") || DEFAULT_OWNER
  const text = alertText(d, c)
  const jobs = [sendWhatsApp(owner, text)]
  if (d.kind !== "visit" || Netlify.env.get("SMS_FOR_VISITS") !== "no") jobs.push(sendSMS(owner, text))
  const res = await Promise.allSettled(jobs)
  const out = res.map((r) => (r.status === "fulfilled" ? r.value : "error: " + r.reason?.message))
  console.log(d.kind, out.join(" | "))
  return Response.json({ ok: true })
}

export const config = {
  // stop anyone from using this endpoint to flood the owner's phone
  rateLimit: { windowLimit: 30, windowSize: 60, aggregateBy: ["ip", "domain"] },
}
