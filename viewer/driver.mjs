// Browser orchestration: one outstanding fetch, with pure scheduling decisions.
import {emptyQueue, queueChange, takeRead, skipRead, completeRead} from './queue.mjs';
import {planChange} from './changes.mjs';
import {basisRequest} from './basis.mjs';
import {readRequest} from './reads.mjs';

export class ReadDriver extends EventTarget {
  #queue = emptyQueue();
  #running = null;

  get state() { return this.#queue; }

  change(action, context) {
    this.#queue = queueChange(this.#queue, planChange(action, context));
    if (!this.#running) {
      this.#running = Promise.resolve().then(() => this.#drain())
        .finally(() => { this.#running = null; });
    }
    this.#notify();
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
        outcome = {result: await readRequest(request)};
      } catch (error) {
        outcome = {error};
      }
      this.#queue = completeRead(this.#queue, entry, outcome, new Date().toISOString());
      this.#notify();
    }
  }
}
