// Visibility is the rendered result (test review 13), not the `hidden` property or a CSS mechanism.
// The function is self-contained, because browser checks evaluate its source in the page.
export function shown(item) {
  return item.checkVisibility({visibilityProperty: true, opacityProperty: true}) &&
    [...item.getClientRects()].some(box => box.width > 0 && box.height > 0);
}
