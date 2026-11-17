// Browser orchestration: one outstanding fetch, with pure scheduling decisions.
import {emptyQueue, queueChange, takeRead, skipRead, completeRead} from './queue.mjs';
import {planChange} from './changes.mjs';
import {basisRequest} from './basis.mjs';
import {ReadTransport} from './reads.mjs';

export class ReadDriver extends EventTarget {
  #queue = emptyQueue();
  #running = null;
  #transport;
  #clock;

  // Null clock disables wall-time sampling; null transport disables network I/O.
  constructor({transport = new ReadTransport(), clock = Date} = {}) {
    super();
    this.#transport = transport ?? new ReadTransport({fetch: null});
    this.#clock = clock;
  }

  get state() { return this.#queue; }

  change(action, context) {
    this.#queue = queueChange(this.#queue, planChange(action, context));
    this.#start();
    this.#notify();
    return this.#running;
  }

  #start() {
    if (this.#running) return;
    this.#running = Promise.resolve().then(() => this.#drain())
      .finally(() => {
        this.#running = null;
        // A DOM observer can queue a change after the last completion notification
        // but before this promise settles. Do not leave that change waiting.
        if (this.#queue.pending.length) return this.#start();
      });
    return this.#running;
  }

  #notify() { this.dispatchEvent(new Event('change')); }

  async #drain() {
    while (this.#queue.pending.length) {
      const next = this.#queue.pending[0];
      const request = next.edge
        ? basisRequest(next, this.#queue.regions['evidence-status']).request
        : next.request;
      if (!request) {
        this.#queue = skipRead(this.#queue);
        this.#notify();
        continue;
      }
      this.#queue = takeRead(this.#queue);
      const entry = this.#queue.active;
      this.#notify();
      let outcome;
      try {
        outcome = {result: await this.#transport.readRequest(request)};
      } catch (error) {
        outcome = {error};
      }
      this.#queue = completeRead(this.#queue, entry, outcome, this.#clock === null ? null : new this.#clock().toISOString());
      this.#notify();
    }
  }
}
