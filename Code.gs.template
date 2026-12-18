/**
 * Darwin: leaderboard, kept in the "Scores" tab of the Darwin Google Sheet.
 * The question bank lives in the game itself (bank.json) and is copied to the "Question bank" tab in play order.
 *
 * Set-up (once):
 *   1. Make a new Apps Script project (script.google.com, New project). Paste this whole file in, replacing the default code. Save.
 *   2. Deploy > New deployment > Select type: Web app. Execute as: Me. Who has access: Anyone. Deploy.
 *      Approve the permissions when asked. Copy the web app URL.
 *   3. Put the URL into API_URL near the bottom of engine.js and run python3 build.py (or send it to Claude).
 */

const SHEET_ID = '1OUKH60xd6_Me9rPQEZApeScNk38w2JnDVYddejeDEdM'; // Web trivia > Darwin > Darwin question bank and leaderboard
const SCORES = 'Scores';

function scoresTab_() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  let sh = ss.getSheetByName(SCORES);
  if (!sh) {
    sh = ss.insertSheet(SCORES);
    sh.appendRow(['time', 'stage', 'name', 'score', 'port']);
    sh.setFrozenRows(1);
  }
  return sh;
}

function doGet(e) {
  const p = (e && e.parameter) || {};
  const stage = Number(p.stage) || 0;
  const rows = scoresTab_().getDataRange().getValues().slice(1)
    .filter(r => Number(r[1]) === stage && String(r[2]) !== '')
    .map(r => ({ name: String(r[2]), score: Number(r[3]) || 0, hp: Number(r[4]) || 0 }));
  rows.sort((a, b) => b.score - a.score);
  return json_({ rows: rows.slice(0, 50) });
}

function doPost(e) {
  let d = {};
  try { d = JSON.parse((e && e.postData && e.postData.contents) || '{}'); } catch (err) { return json_({ ok: false }); }
  const name = String(d.name || '').trim().slice(0, 20);
  const stage = Math.floor(Number(d.stage));
  const score = Math.max(0, Math.min(1000, Math.floor(Number(d.score) || 0)));
  const hp = Math.max(0, Math.min(21, Math.floor(Number(d.hp) || 0)));
  if (!name || !(stage > 0)) return json_({ ok: false });
  scoresTab_().appendRow([new Date(), stage, name, score, hp]);
  return json_({ ok: true });
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
