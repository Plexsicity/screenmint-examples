// Node.js 22+. Preview any recipe without a key. Only --send makes a request.
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const api = 'https://api.screenmint.dev/v1/';
const recipes = JSON.parse(readFileSync(new URL('./recipes.json', import.meta.url), 'utf8'));
const paths = { screenshot: 'screenshot', pdf: 'screenshot', card: 'og', video: 'video', smooth: 'video' };
const jobId = /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i;

async function request(path, body) {
  const key = process.env.SCREENMINT_KEY;
  if (!key || !/^[!-~]+$/.test(key)) throw Error('Set SCREENMINT_KEY in your environment first.');
  let response;
  try {
    response = await fetch(api + path, {
      method: body ? 'POST' : 'GET',
      headers: { 'X-API-Key': key, 'Content-Type': 'application/json' },
      body: body ? JSON.stringify(body) : undefined,
      redirect: 'error',
      signal: AbortSignal.timeout(90000),
    });
  } catch {
    throw Error('Network error. Check the dashboard before retrying a capture.');
  }
  if (!response.ok) throw Error('HTTP ' + response.status + '. See https://screenmint.dev/docs#errors');
  return response.json().catch(() => { throw Error('Invalid API response. Check the dashboard.'); });
}

function result(data) {
  if (data?.status === 'failed') throw Error('Video job failed. Check the dashboard.');
  if (typeof data?.url === 'string' && /^https:\/\/[^\s]+$/.test(data.url)) {
    return { url: data.url };
  }
  if (jobId.test(data?.job_id) && ['queued', 'processing'].includes(data.status)) {
    return { status: data.status, job_id: data.job_id };
  }
  throw Error('Unexpected result. Check the dashboard before retrying.');
}

export async function run(args, send = request) {
  const live = args.at(-1) === '--send';
  const params = live ? args.slice(0, -1) : args;
  const [name, id] = params;

  // Build the polling path here. Never send a key to a URL in a response.
  if (name === 'status' && params.length === 2 && jobId.test(id)) {
    const path = 'video/jobs/' + id;
    return live ? result(await send(path)) : { method: 'GET', url: api + path };
  }
  if (params.length !== 1 || !Object.hasOwn(paths, name)) {
    throw Error('Use node capture.mjs screenshot|pdf|card|video|smooth|status JOB_ID [--send]');
  }

  const path = paths[name];
  const body = recipes[name];
  if (!body || typeof body !== 'object' || Array.isArray(body)) throw Error('Invalid recipe.');
  const video = path === 'video';
  if (video && (!Number.isInteger(body.seconds) || body.seconds < 1 || body.seconds > 60)) {
    throw Error('Set seconds to a whole number from 1 to 60.');
  }
  const credits = video ? Math.ceil(body.seconds / 2) : 1;
  if (!live) return { method: 'POST', url: api + path, body, credits };

  const usage = await send('usage');
  const { plan, renders_limit: limit, renders_used: used } = usage;
  if (![limit, used].every(v => Number.isSafeInteger(v) && v >= 0) || limit - used < credits) {
    throw Error('Cannot confirm enough credits. Check your usage.');
  }
  if (video && body.async && !['starter', 'pro'].includes(String(plan).toLowerCase())) {
    throw Error('Smooth capture needs Starter or Pro. Try the video recipe on Free.');
  }
  return result(await send(path, body));
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    console.log(JSON.stringify(await run(process.argv.slice(2)), null, 2));
  } catch (err) {
    console.error(err.message);
    process.exitCode = 1;
  }
}
