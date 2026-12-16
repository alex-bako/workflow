// Calls fn at most once per `ms`; calls in between are dropped.
export function throttle(fn, ms, now = Date.now) {
  let last = -Infinity;
  return (...args) => {
    if (now() - last < ms) return;
    last = now();
    fn(...args);
  };
}
