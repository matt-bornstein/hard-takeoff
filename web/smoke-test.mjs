#!/usr/bin/env node

const endpoint = process.env.CDP_ENDPOINT || 'http://127.0.0.1:9222';
const url = process.argv[2] || 'http://127.0.0.1:8080/?smoke=1&timeoutMs=120000';
const timeoutMs = Number(process.env.SMOKE_TIMEOUT_MS || '180000');

async function json(path, options) {
	const response = await fetch(endpoint + path, options);
	if (!response.ok)
		throw new Error(`${path} failed: ${response.status}`);

	return await response.json();
}

function cdp(wsUrl) {
	let nextId = 1;
	const pending = new Map();
	const listeners = new Map();
	const ws = new WebSocket(wsUrl);

	ws.onmessage = event => {
		const message = JSON.parse(event.data);
		if (message.id && pending.has(message.id)) {
			const { resolve, reject } = pending.get(message.id);
			pending.delete(message.id);
			if (message.error)
				reject(new Error(message.error.message));
			else
				resolve(message.result);
			return;
		}

		if (message.method && listeners.has(message.method)) {
			for (const listener of listeners.get(message.method))
				listener(message.params || {});
		}
	};

	return {
		open: () => new Promise((resolve, reject) => {
			ws.onopen = resolve;
			ws.onerror = reject;
		}),
		close: () => ws.close(),
		send(method, params = {}) {
			const id = nextId++;
			ws.send(JSON.stringify({ id, method, params }));
			return new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
		},
		on(method, listener) {
			if (!listeners.has(method))
				listeners.set(method, []);
			listeners.get(method).push(listener);
		},
	};
}

async function main() {
	const target = await json('/json/new?' + encodeURIComponent(url), { method: 'PUT' });
	const client = cdp(target.webSocketDebuggerUrl);
	const logs = [];
	await client.open();
	client.on('Runtime.consoleAPICalled', event => {
		const text = event.args.map(arg => arg.value ?? arg.description ?? '').join(' ');
		logs.push(`[console.${event.type}] ${text}`);
		console.log(logs[logs.length - 1]);
	});
	client.on('Runtime.exceptionThrown', event => {
		const text = event.exceptionDetails?.text || 'exception';
		logs.push(`[exception] ${text}`);
		console.log(logs[logs.length - 1]);
	});
	await client.send('Runtime.enable');
	await client.send('Page.enable');

	const deadline = Date.now() + timeoutMs;
	let last = null;
	while (Date.now() < deadline) {
		const result = await client.send('Runtime.evaluate', {
			expression: `(() => ({
				phase: document.body && document.body.dataset.bootState || null,
				status: window.OpenRABootState && window.OpenRABootState.status || null,
				error: window.OpenRABootState && window.OpenRABootState.error || null,
				title: document.title
			}))()`,
			returnByValue: true,
		});
		last = result.result.value;
		console.log(`[state] ${JSON.stringify(last)}`);
		if (last.phase === 'smoke-passed') {
			client.close();
			return;
		}

		if (last.phase === 'failed')
			throw new Error(last.error || 'browser smoke failed');

		await new Promise(resolve => setTimeout(resolve, 2000));
	}

	throw new Error(`Timed out waiting for smoke-passed; last=${JSON.stringify(last)}`);
}

main().catch(error => {
	console.error(error.stack || error.message || String(error));
	process.exit(1);
});
