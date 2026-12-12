// Approximate the screenplay direction with one restrained move on a single still.
export function cameraTransform(direction: string, progress: number) {
  const instruction = direction.toLowerCase();
  const t = progress * progress * (3 - 2 * progress);
  if (/pullback|pull out|pull-out/.test(instruction)) return `scale(${1.065 - 0.065 * t})`;
  if (/descending|descent|upward tilt|tilt upward|slow tilt/.test(instruction)) {
    const y = /descending|descent/.test(instruction) ? 24 - 48 * t : -24 + 48 * t;
    return `translateY(${y}px) scale(1.07)`;
  }
  if (/pan|lateral|slide|orbit|sideways/.test(instruction)) {
    return `translateX(${-21 + 42 * t}px) scale(1.065)`;
  }
  if (/tracking|push|approach|forward|drift/.test(instruction)) return `scale(${1 + 0.06 * t})`;
  return 'none';
}
