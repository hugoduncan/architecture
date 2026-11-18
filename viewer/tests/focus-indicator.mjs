// Visible focus is a change in the rendered indicator, not a specific CSS property.
// The function is self-contained, because keyboard flows evaluate its source in the page.
export function focusIndicator(item) {
  const style = getComputedStyle(item);
  return [style.outlineStyle, style.outlineWidth, style.outlineColor, style.outlineOffset,
    style.boxShadow, style.borderTopStyle, style.borderTopWidth, style.borderTopColor].join('|');
}
