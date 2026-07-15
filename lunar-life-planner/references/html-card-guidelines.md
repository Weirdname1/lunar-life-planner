# HTML Card Guidelines

Create a single-file HTML visual card by default. The file should open directly in a browser and be suitable for screenshot sharing.

## Required Format

- Produce complete HTML with `<!doctype html>`, `<html>`, `<head>`, `<style>`, and `<body>`.
- Use embedded CSS in the `<style>` block.
- No external assets, remote fonts, network CSS, JavaScript frameworks, or image dependencies.
- Put the visible design inside one `.planner-card` element.
- Use semantic HTML headings and lists inside the card.
- Save as an `.html` file when filesystem access is available.

## Canvas

- Design for a 1080px by 1350px card by default.
- Center the card on the page.
- Add responsive scaling for narrow screens with `max-width: min(100%, 1080px)`.
- Keep enough padding that screenshots do not feel cramped.
- Avoid tiny text; body text should remain readable in a phone screenshot.

## Visual Style

- Use one traditional color as the main accent.
- Use a quiet paper-like background, but avoid heavy texture.
- Prefer calm contrast, thin borders, generous spacing, and restrained decorative marks.
- Do not create busy illustrations or purely decorative gradients.
- Let "留白" be visible through spacing, not through empty content.

## Content Layout

Recommended card sections:

1. Date or period label
2. Lunar/solar-term inspiration line
3. Theme
4. Color anchor with HEX value
5. Life focus
6. Todo or planning sections
7. White-space/rest section
8. Reflection prompts
9. Small footer note

## Screenshot Notes

- The card should look complete without scrolling at 1080px by 1350px.
- If content is too long, compress wording before shrinking the font.
- Keep the footer small and unobtrusive.
- Do not include usage instructions inside the card.
